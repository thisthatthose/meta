import http.server
import json
import os
import sqlite3
import socket
import urllib.parse
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "legend.db")
MODULES_DIR = os.path.join(BASE_DIR, "modules")
RAW_DIR = os.path.join(BASE_DIR, "inbox", "raw")
CTX_DIR = os.path.join(BASE_DIR, "context")
BAK_DIR = os.path.join(BASE_DIR, "backups")
PORT = 8765


def get_lan_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"


def init_db():
    os.makedirs(MODULES_DIR, exist_ok=True)
    os.makedirs(RAW_DIR, exist_ok=True)
    os.makedirs(CTX_DIR, exist_ok=True)
    os.makedirs(BAK_DIR, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("PRAGMA journal_mode=WAL;")
    cur.execute("""
        CREATE TABLE IF NOT EXISTS entries (
            id TEXT PRIMARY KEY,
            title TEXT,
            cat TEXT,
            seg_type TEXT,
            outcome TEXT,
            reason_tag TEXT,
            source TEXT,
            body TEXT,
            created_at TEXT,
            updated_at TEXT
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            contact_key TEXT PRIMARY KEY,
            name TEXT,
            phone TEXT,
            email TEXT,
            note TEXT,
            status TEXT,
            synced_at TEXT
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS audit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            action TEXT,
            detail TEXT,
            created_at TEXT
        )
    """)
    conn.commit()
    conn.close()


def log_audit(action, detail):
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT INTO audit_logs (action, detail, created_at) VALUES (?, ?, ?)",
        (action, detail, datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
    )
    conn.commit()
    conn.close()


def export_context_md(entries):
    lines = [
        "# PROJECT LEGEND — 최신 맥락 요약 (context.md)",
        f"- 갱신시각: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"- 누적 기록: {len(entries)}건",
        "",
    ]
    for e in entries[:40]:
        lines.append(f"## {e['title']} [{e['cat']}/{e['outcome']}]")
        lines.append(f"- 일시: {e['created_at']} | 유형: {e['seg_type']} | 태그: {e['reason_tag']}")
        if e.get("source"):
            lines.append(f"- 출처: {e['source']}")
        lines.append("")
        lines.append(e["body"])
        lines.append("")
        lines.append("---")
        lines.append("")
    out_path = os.path.join(CTX_DIR, "LEGEND_context_latest.md")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def fetch_state():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    entries = [dict(r) for r in conn.execute("SELECT * FROM entries ORDER BY updated_at DESC, created_at DESC").fetchall()]
    contacts = [dict(r) for r in conn.execute("SELECT * FROM contacts ORDER BY name ASC").fetchall()]
    logs = [dict(r) for r in conn.execute("SELECT * FROM audit_logs ORDER BY id DESC LIMIT 30").fetchall()]
    conn.close()
    for e in entries:
        e["segType"] = e.pop("seg_type", "NONE")
        e["reasonTag"] = e.pop("reason_tag", "NONE")
        e["createdAt"] = e.pop("created_at", "")
        e["updatedAt"] = e.pop("updated_at", "")
    return {"entries": entries, "contacts": contacts, "logs": logs, "basePath": BASE_DIR}


class LegendHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=MODULES_DIR, **kwargs)

    def _send_json(self, payload, code=200):
        raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/api/state":
            return self._send_json(fetch_state())
        if parsed.path == "/":
            self.path = "/LEGEND_Console.html"
        return super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length).decode("utf-8", errors="replace")
        try:
            data = json.loads(raw) if raw else {}
        except Exception:
            data = {}

        conn = sqlite3.connect(DB_PATH)
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if parsed.path == "/api/entry/save":
            eid = data.get("id") or f"leg_{int(datetime.now().timestamp()*1000)}"
            title = data.get("title") or (data.get("body", "").splitlines() or ["제목 없음"])[0][:32]
            cat = data.get("cat", "SALES")
            seg = data.get("segType", "NONE")
            outcome = data.get("outcome", "OPEN")
            reason = data.get("reasonTag", "NONE")
            source = data.get("source", "")
            body = data.get("body", "")
            created = data.get("createdAt") or now

            conn.execute("""
                INSERT INTO entries (id, title, cat, seg_type, outcome, reason_tag, source, body, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(id) DO UPDATE SET
                    title=excluded.title, cat=excluded.cat, seg_type=excluded.seg_type,
                    outcome=excluded.outcome, reason_tag=excluded.reason_tag,
                    source=excluded.source, body=excluded.body, updated_at=excluded.updated_at
            """, (eid, title, cat, seg, outcome, reason, source, body, created, now))
            conn.commit()
            conn.close()

            safe_title = "".join(c if c.isalnum() or c in "-_가-힣" else "_" for c in title)[:36]
            raw_file = os.path.join(RAW_DIR, f"{now[:10]}_{safe_title}_{eid[-6:]}.md")
            with open(raw_file, "w", encoding="utf-8") as f:
                f.write(f"# {title}\n- 시각: {now}\n- 분류: {cat} / {outcome}\n- 출처: {source}\n\n{body}\n")

            state = fetch_state()
            export_context_md(state["entries"])
            log_audit("SAVE_ENTRY", f"{eid}: {title}")
            return self._send_json({"ok": True, "id": eid, "state": state})

        if parsed.path == "/api/entry/delete":
            eid = data.get("id")
            if eid:
                conn.execute("DELETE FROM entries WHERE id=?", (eid,))
                conn.commit()
                log_audit("DELETE_ENTRY", eid)
            conn.close()
            return self._send_json({"ok": True, "state": fetch_state()})

        if parsed.path == "/api/contacts/merge":
            incoming = data.get("contacts", [])
            added = updated = 0
            for c in incoming:
                phone_norm = "".join(ch for ch in str(c.get("phone", "")) if ch.isdigit())
                email_norm = str(c.get("email", "")).strip().lower()
                name_norm = str(c.get("name", "")).strip().lower()
                key = phone_norm or email_norm or name_norm
                if not key:
                    continue
                row = conn.execute("SELECT * FROM contacts WHERE contact_key=?", (key,)).fetchone()
                if not row:
                    conn.execute(
                        "INSERT INTO contacts (contact_key, name, phone, email, note, status, synced_at) VALUES (?, ?, ?, ?, ?, 'NEW', ?)",
                        (key, c.get("name", ""), c.get("phone", ""), c.get("email", ""), c.get("note", ""), now),
                    )
                    added += 1
                else:
                    old_name, old_phone, old_email, old_note = row[1], row[2], row[3], row[4]
                    new_name = c.get("name") or old_name
                    new_phone = c.get("phone") or old_phone
                    new_email = c.get("email") or old_email
                    new_note = old_note or c.get("note", "")
                    if (new_name, new_phone, new_email) != (old_name, old_phone, old_email):
                        conn.execute(
                            "UPDATE contacts SET name=?, phone=?, email=?, note=?, status='UPDATED', synced_at=? WHERE contact_key=?",
                            (new_name, new_phone, new_email, new_note, now, key),
                        )
                        updated += 1
                    else:
                        conn.execute("UPDATE contacts SET status='SAME', synced_at=? WHERE contact_key=?", (now, key))
            conn.commit()
            conn.close()
            log_audit("MERGE_CONTACTS", f"+{added} / ~{updated}")
            return self._send_json({"ok": True, "added": added, "updated": updated, "state": fetch_state()})

        if parsed.path == "/api/snapshot":
            state = fetch_state()
            snap_path = os.path.join(BAK_DIR, f"legend_snapshot_{datetime.now().strftime('%Y-%m-%d_%H%M%S')}.json")
            with open(snap_path, "w", encoding="utf-8") as f:
                json.dump(state, f, ensure_ascii=False, indent=2)
            export_context_md(state["entries"])
            conn.close()
            log_audit("SNAPSHOT", os.path.basename(snap_path))
            return self._send_json({"ok": True, "path": snap_path})

        conn.close()
        self._send_json({"ok": False, "error": "unknown endpoint"}, 404)

    def log_message(self, format, *args):
        return


def main():
    init_db()
    ip = get_lan_ip()
    server = http.server.ThreadingHTTPServer(("0.0.0.0", PORT), LegendHandler)
    print("==========================================")
    print(" PROJECT LEGEND LOCAL SERVER (SSOT)")
    print(f" PC 접속:     http://127.0.0.1:{PORT}/")
    print(f" 외부/망 접속: http://{ip}:{PORT}/  (Tailscale 권장)")
    print(f" DB 경로:     {DB_PATH}")
    print("==========================================")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n서버 종료")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
