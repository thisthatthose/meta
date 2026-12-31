# 프로젝트 기획 검토 및 MVP 재설정 - Google Gemini
- 출처 URL: https://gemini.google.com/app/eaaa56857b5bd144?is_sa=1&is_sa=1&android-min-version=301356232&ios-min-version=322.0&campaign_id=bkws&utm_source=sem&utm_source=google&utm_medium=paid-media&utm_medium=cpc&utm_campaign=bkws&utm_campaign=2024koKR_gemfeb&pt=9008&mt=8&ct=p-growth-sem-bkws&gclsrc=aw.ds&gad_source=1&gad_campaignid=21109724830&gbraid=0AAAAApk5Bhk_86g_q5RQgfgMh0oWosu2c&gclid=Cj0KCQiAxonKBhC1ARIsAIHq_lvcsaSOcqOqNwAoBijjapOTF7KzeSFHtRx9yiUgAgjh2nslUPZzQLAaAkLIEALw_wcB
- 추출 시각: 2026-12-30 09:57
- 추출 턴 수: 7

---
### [TURN_4]
Your HTML file is ready

PROJECT_LEGEND_prototype
 HTML 
열기
구현된 프로토타입(PROJECT_LEGEND_prototype.html) 요약

브라우저에서 바로 열어 클릭해 볼 수 있는 단일 파일 3-Pane 고대비 다크 콘솔형 초안입니다.

좌측 패널 (Workspace / Core Entities): HOME, PEOPLE, KNOWLEDGE, STORE 내비게이션과 더미 엔티티(김민수 고객, 현대자동차, G80) 바로가기

중앙 패널 (메인 워크스페이스): 선택한 엔티티의 메타데이터 카드, KPI 요약, 원본·AI 추정값이 시각적으로 분리된 이벤트 타임라인, 하단 인라인 빠른 이벤트 기록(Enter 추가)

우측 패널 (연결/컨텍스트): 연결된 엔티티 클릭 이동(고객 ↔ 현대자동차 ↔ G80), 수익/비용 요약 표(현실 장부 분리), STORE / INBOX 대기 항목

상단 바: Ctrl + K 명령 팔레트(통합 검색 모달) 및 REAL / LEGEND 모드 토글 스위치

다음 단계 제안

이 화면 뼈대가 맞다면, 이어서 PROJECT_LEGEND_schema.sql(SQLite + FTS5 스키마)과 context.md(MVP 범위·제외 기능·보존 원칙 기준서)도 바로 생성하겠습니다.

---

### [TURN_7]
결론

맞다. 영업거점·주변 관계망(ASCII/노드 도식)과 고객 유형별 대처·퀘스트 플레이북을 고정해 두면, 3-Pane GUI나 화려한 맵 없이도 근무 중 '누구에게·언제·어떤 액션을 할지'가 즉시 결정된다. 단, 고객 유형은 8유형(장기~관계)으로 묶되 실행 퀘스트는 '연락·제안·검증' 3종 템플릿으로만 정형화해야 현장에서 기록 피로가 없다.

1. 거점·주변 관계 시각화 (맵 대체용 텍스트/노드 뷰)

외부 지도 API나 2D/3D 에디터 대신 현대자동차 화원명곡대리점(거점)을 중심으로 한 방사형 텍스트·노드 다이어그램으로 충분하다.

Directory tree
Tree
코드
[거점: 현대자동차 화원명곡대리점]
Copy path
권역 A (달성군·화원·명곡): 출고/사후관리 고객, 시승·정비 접점
Copy path
권역 B (대구 시내·법인/상용): 견적·리스/렌트 검토군
Copy path
관계 레이어: [고객] ──(차종/재고)── [G80/아이오닉5] ──(조건)── [프로모션/문서]
Copy path

표시 규칙: 거리·좌표보다 접촉 경과일(D+N), 미결 약속 여부, 재구매/소개 가능성을 노드에 병기해 '방치된 관계'가 시각적으로 튀게 만든다.

확장 조건: 실제 방문 동선 최적화가 필요할 때만 REAL MAP 핀을 붙이고, 기본 근무 화면은 이 노드/표로 유지한다
.   
PROJECT_LEGEND_통합기획_개념서.docx

2. 고객 유형별 대처방안 & 정형화 퀘스트

고객을 게임의 '적'이 아니라 상태값(온도·구매시점·관계깊이)으로 분류하고, 유형마다 고정 퀘스트(체크리스트 1~2줄)를 매핑한다.

고객 유형	핵심 특징	대처 원칙	정형 퀘스트 (다음 행동)
장기 검토형	비교·조건 확인만 반복	압박 금지, 기준표·차이점만 제공	Q-CHK 분기 조건 변경 시 1줄 요약 공유
단기/즉결형	납기·재고·금융 조건 민감	선택지 축소, 실부담액 즉시 제시	Q-STK 가용 재고·인도 일정 확인 후 회신
가격/혜택 민감형	프로모션·세금·카드 비교	총비용·환수/취소 조건 투명 고지	Q-CMP 현금/할부/리스 3안 비교표 발송
법인/사업자형	세무·부가세·차량운용 중시	증빙·비용처리 구조 중심 설명	Q-BIZ 사업자 구분·운용 목적 확인 메모
출고/사후관리형	인도 후 관리·불만 예방	선제적 점검·계절 이슈 안내	Q-CARE D+14/계절 전환 시 안부·점검 콜
재구매/교체형	보유 차량 노후·생애주기 변화	기존 이력 기반 트레이드인 제안	Q-REP 잔여가치·신형 변경점 브리핑
소개/레퍼럴형	지인 추천 의향·이력 보유	감사 기록·보답 기준 명확화	Q-REF 소개 건 진행 상태 공유 및 감사 기록
관계/휴면형	장기 무응답·이탈 징후	강제 접촉 퀘스트 금지, 트리거 대기	Q-WAIT 쿨다운 유지(명절·이벤트만 1회)
3. 근무 환경 세팅 (실행 퀘스트가 DB와 맞물리는 법)

퀘스트 생성 규칙: 상담 기록(EVENT LOG) 저장 시 유형 태그가 붙으면, 사전에 정의된 퀘스트 템플릿이 Task(대기/승인)로 1건만 자동 생성된다
.   
PROJECT_LEGEND_통합기획_개념서.docx

완료 판정: 완료(결과 1줄) 또는 보류(사유·재알림일) 중 하나로만 닫아, '미처리 퀘스트 누적=누락 위험'으로 읽히게 한다.

금지 장치: 기획서 원칙대로 연락 거부·휴면 고객에게 반복 푸시 퀘스트를 걸지 않는다
.   
PROJECT_LEGEND_통합기획_개념서.docx

실행

플레이북 고정: 위 8유형 표를 context.md 또는 playbooks.json으로 저장해 AI 참모가 상담 요약 시 유형·퀘스트 후보만 제안하게 한다
.   
PROJECT_LEGEND_통합기획_개념서.docx

스키마 반영: entities에 segment_type, last_touch_at, cooldown_until을 두고 tasks 테이블에 quest_code(Q-*) 컬럼을 추가한다
.   
PROJECT_LEGEND_통합기획_개념서.docx

첫 검증: 실제 출고·상담 고객 5명만 넣어 거점 노드 뷰 + 유형별 퀘스트 큐가 하루 근무 흐름을 줄여주는지 확인한다.

---

### [TURN_11]
결론

지금 시점에서 가장 적합한 전개 방향은 "개인 메타데이터 서비스(거대 플랫폼)"를 처음부터 만드는 것이 아니라, 방금 아이디어로 낸 『AI 대화·생각 아카이브(context.md 자동 축적기)』를 PROJECT LEGEND의 1호 모듈(MVP)로 먼저 뽑는 것이다. 이는 기존에 여러 AI(Gemini·ChatGPT·Claude)를 오가며 context.md로 맥락을 유지하는 실사용 패턴과 정확히 일치하며, 1인 개발로 1주일 안에 완성·검증할 수 있는 가장 현실적인 출발점이다.

1. 제안: 어떤 방향으로 전개하는 것이 최적인가
① 최선안 — 『AI 대화·메모 아카이브』를 코어 엔진으로 먼저 구축

왜 최선인가: 지금 PROJECT LEGEND의 핵심 고민은 "무규칙으로 쏟아내는 생각·대화·메모를 어떻게 DB화하고 재활용할까"다. 거창한 CRM이나 월드 에디터보다 대화 링크/텍스트 붙여넣기 → 핵심 결정·할 일·키워드 자동 추출 → 로컬 Markdown/JSON 저장이 훨씬 작고, 오늘 당장 쓸모가 있다.

구조적 연결: 이 아카이브가 쌓이면 그게 곧 '나의 사고·습관·사용 언어'가 담긴 1차 개인 메타데이터 DB가 된다. 여기에 고객·차량 태그만 붙이면 자연스럽게 PROJECT LEGEND의 KNOWLEDGE·EVENT LOG로 확장된다.

② 차선·대안 — 모듈형으로 접목할 수 있는 시스템
구분	방향	장점	한계 / 주의점
차선 A	Obsidian / Logseq + 로컬 스크립트	DB·UI 개발 공수 0. 마크다운 원본 보존, 링크 그래프·플러그인 즉시 활용	영업 수익/환수 계산, 8유형 성사율 통계는 별도 스크립트 필요
차선 B	개인 메타데이터 서비스(웹 SaaS화)	장기적으로 타인(영업인·1인 사업자)에게도 판매·확장 가능	개인정보·보안·인증·유지보수 비용 폭증. 내 실사용 검증 전 착수 금지
권장 조합	로컬 Markdown(context.md) + 경량 SQLite(FTS5) + 단일 HTML 콘솔	원본이 파일로 남아 영구 보존되고, 다른 AI에 복붙하기 최상	초기 동기화는 수동/Tailscale 수준으로 제한
③ '개개인의 메타데이터 서비스' 구상에 대한 판단

가능성: "내가 누구와 어떤 대화를 했고, 어떤 기준으로 결정하며, 어떤 언어를 쓰는지"를 AI가 읽을 수 있는 표준 포맷(context.md / JSON)으로 관리하는 수요는 커지고 있다.

현실적 순서: 남에게 파는 서비스(B2C)부터 기획하면 UI·회원가입·보안에서 지친다. ① 내가 쓰는 로컬 아카이브(0원, 1인) → ② 30일 이상 누적 후 '이 구조가 진짜 의사결정을 돕는지' 검증 → ③ 검증된 템플릿/도구만 외부 공개 순서를 권한다.

2. 지금까지의 대화 내용 마크다운 정리 (PROJECT_LEGEND_context.md 초안)

아래 블록을 그대로 복사해 로컬 context.md로 저장하면, 다른 AI 세션에서도 지금까지의 맥락과 설계 결정을 손실 없이 이어갈 수 있다.

Markdown
# PROJECT LEGEND — 통합 기획 및 설계 기준서 (context.md)
- 작성/갱신일: 2026-12-30
- 상태: 설계·프로토타입 단계 (전체 진척률 약 10%)
- 목표: 현실의 인물·관계·영업·생각·자료를 하나의 체계로 연결하고, 원본 보존 원칙 아래 탐색·결정·성장을 돕는 개인용 운영체계.

## 1. 핵심 설계 원칙
1. **현실 우선:** 실제 수익·지출·계약·고객 기록과 게임 보상을 분리한다.
2. **원본 보존:** 수정·동기화·AI 요약이 과거 원본을 덮어쓰지 않도록 `RAW` / `EVENT LOG` / `CURRENT STATE` / `DERIVED DATA(AI 추정)`를 분리한다.
3. **단일 기록, 다중 활용:** 입력은 가볍게(한 줄·접두어), 규칙성과 구조화는 저장 계층(DB)에서 처리한다.
4. **사용자 통제:** AI 외부 전송 전 최소 데이터 마스킹, 중요 변경·일정·연락은 승인 후 반영.

## 2. 확정된 구동환경 및 UI 방향
- **주 환경 (SSOT):** Windows 11 데스크톱 (`saang`) 로컬 SQLite(WAL, FTS5) + 별도 첨부파일 폴더(`attachments/{hash}`).
- **모바일 연동:** 갤럭시 S20 노트는 전체 앱 중복 설치 대신 `Tailscale` / 공유 인텐트 기반 조회 및 `INBOX` 입력 클라이언트로 활용.
- **UI 방향:** 화려한 3D/GUI 배제. KOEI 삼국지·고전 텍스트 RPG 스타일의 **고밀도 텍스트 콘솔 (3-Pane 다크 테마 + `Ctrl+K` 명령 팔레트)**.
  - 1차 프로토타입: `PROJECT_LEGEND_prototype.html` 생성 완료 (초안 반영률 약 30%).

## 3. 핵심 도메인 기능 (MVP 우선순위)
- **엔티티 4축 단순화:** `entities(person|org|product|place|doc|goal|store_item)`, `relations`, `events`, `transactions`, `change_logs`.
- **영업거점 & 고객 8유형 플레이북:**
  - 화원명곡대리점 중심 방사형 텍스트/노드 뷰 (지도 API 후순위).
  - 고객 8유형(장기~관계)별 대처 원칙 및 정형 퀘스트(`Q-CHK`, `Q-STK`, `Q-CMP`, `Q-BIZ`, `Q-CARE`, `Q-REP`, `Q-REF`, `Q-WAIT`).
- **통계·분석 구조:** 상담/거래 종료 시 3개 코드 기록 → 월/분기 결산 리포트 생성.
  - `outcome`: `WON` / `LOST` / `HOLD` / `OPEN`
  - `loss_reason`: `PRICE` / `DELIVERY` / `COMPETITOR` / `FINANCE` / `CANCEL`
  - `question_tag`: `Q-PRICE` / `Q-TAX` / `Q-OPT` / `Q-DATE` / `Q-CARE`
- **Google 주소록 연동:** 실시간 양방향 동기화(충돌·필드 손실 위험) 대신, PROJECT LEGEND를 마스터로 두고 Google Contacts는 단방향/주기적 백업·발신 브리지로 사용.
- **무규칙 일기·메모 프로토콜:** 자유 작성 → 접두어 파싱(`@인물`, `^거점/제품`, `#유형`, `~일정`, `=금액`) → 원본 보존 + 어휘·습관 메타데이터(`DERIVED DATA`) 추출.

## 4. 제외·보류 항목 (1차 스코프 밖)
- Android 통화·SMS·Google 검색 기록 전면 자동 수집 (OS 권한/정책 제약).
- 초기 2D/3D 자체 월드 에디터 및 전투형 RPG 시스템.
- 고객을 게임의 적/공략 대상으로 표현하는 기능.

## 5. 신규 피벗 아이디어 (2026-12-30)
- **AI 대화·생각 아카이브(대화 축적 프로그램):** 여러 AI와 나눈 대화 링크/텍스트를 수집·분석해 결정사항·질문·인사이트를 마크다운/DB로 자동 축적하고, 다른 AI와 소통할 때 `context.md`로 재활용.
- **장기 비전:** 개개인의 사고·습관·언어를 구조화하는 개인 메타데이터 서비스.

## 6. 다음 실행 과제
1. `AI 대화 아카이브(단일 HTML 또는 Python 스크립트)` MVP 제작으로 '무규칙 텍스트 → 구조화 마크다운/DB' 파이프라인을 가장 먼저 검증.
2. `PROJECT_LEGEND_schema.sql` 작성 (`entities`, `relations`, `events`, `transactions`, `change_logs`, `journal_entries`, FTS5).
3. 실제 상담·대화 데이터 30건을 누적해 통계·메타데이터의 실효성 검증.

3. 실행 제안

위 마크다운 내용을 PROJECT_LEGEND_context.md로 저장해 기준점으로 고정한다.

"AI 대화 링크/텍스트 → 구조화 마크다운·JSON 아카이브"를 실제로 돌리는 경량 도구(Python 스크립트 또는 단일 HTML 파서)부터 바로 만들지, 아니면 PROJECT_LEGEND_schema.sql을 먼저 뽑을지 정해 주면 이어서 즉시 생성하겠다.

---

### [TURN_12]
결론
LEGEND_M1_Archive
 HTML 
열기

가장 먼저 구축할 전초작업(Module 1)으로 『AI 대화·생각 메타데이터 아카이브 (LEGEND_M1_Archive.html)』를 제작했다. 거대한 통합 플랫폼을 한 번에 짜는 대신, 무규칙 텍스트(AI 대화·상담 메모·일기)를 프로토콜로 파싱해 원본(RAW)과 추출 메타데이터(DERIVED)로 분리 저장하고 context.md로 즉시 뽑아내는 단일 파일 도구부터 검증하는 것이 가장 빠르고 실패 확률이 낮다.

이 단계를 1순위로 선택한 이유

즉시 실사용 가능: 설치나 서버 없이 브라우저에서 바로 열어 Gemini·ChatGPT·Claude와 나눈 대화나 상담 메모를 던져 넣으면 된다.

모든 하위 모듈의 공통 엔진: 앞으로 붙일 CRM(M2), 영업 퀘스트·통계(M3), STORE(M4)가 전부 "무규칙 입력 → 구조화 메타데이터 추출"이라는 같은 파이프라인을 쓴다.

데이터 이식성 보장: 브라우저 localStorage에 저장되지만 JSON 백업과 context.md 원클릭 복사를 내장해, 추후 SQLite로 옮기거나 다른 AI 세션에 맥락을 넘길 때 그대로 재활용된다.

모듈 구성 (LEGEND_M1_Archive.html)

좌측 (검색·분류): 키워드/@인물 통합 검색 및 소분류 필터(AI 대화, 영업/상담, 생각/일기, 기획/아이디어)

중앙 (원본 입력 — RAW): 제목·출처(공유 링크)·자유 본문 입력, Ctrl+S 즉시 저장

우측 (자동 파싱 — DERIVED):

프로토콜 태그 추출: @인물, ^거점/제품, #태그/유형, ~일정, =금액

언어·사고 지표: 글자 수, 질문(?) 수, 결정 신호 단어 수, 문단 수, 상위 반복 어휘

Markdown 미리보기: 다른 AI에 바로 붙여넣을 수 있는 정형 포맷 실시간 생성

전체 소분류 구축 로드맵 (향후 통합 순서)

M1 — AI 대화·생각 아카이브 (이번 완료): 무규칙 입력 → 프로토콜 파싱 → context.md 축적

M2 — 영업 CRM & 8유형 퀘스트 큐: 고객 상태(WON/LOST/HOLD), 실패 사유, 질문 태그 집계

M3 — 현실 경제 장부 & 수익/환수 모듈: 예상·확정·지출·실질 수익 분리 계산

M4 — STORE / INBOX 수집함: 모바일 공유 링크·위시리스트·구매 시뮬레이션

통합 — 로컬 SQLite(schema.sql) + 3-Pane 콘솔: M1~M4의 JSON 데이터를 단일 DB로 병합하고 Ctrl+K 통합 검색으로 연결

---

### [TURN_14]
결론

오늘 대화를 남기는 가장 확실한 방법은 브라우저에서 오늘 대화 전체를 선택·복사해 C:\ProjectLegend\inbox\raw\2026-12-30_gemini_legend.md로 저장한 뒤, LEGEND_M1_Archive.html에 붙여넣어 JSON 백업과 context.md 요약본을 동시에 뽑는 것이다. 프로젝트가 무너지지 않으려면 '원본은 파일로, 상태는 DB/JSON으로, 다음 AI 전달은 요약본으로' 나누는 5단계 운영 프로토콜을 고정해야 한다.

1. 오늘 대화 출력 및 적재 절차 (즉시 실행)

원본 저장 (손실 방지): 오늘 나눈 대화 전체를 복사해 C:\ProjectLegend\inbox\raw\2026-12-30_gemini_legend.md로 저장한다(수정·요약 금지).

M1 적재: LEGEND_M1_Archive.html을 열고 분류를 AI_CHAT, 출처를 Gemini 2026-12-30으로 지정한 뒤 원문을 붙여넣고 Ctrl+S로 저장한다
.   
LEGEND_M1_Archive.html

2중 백업 생성:

상단 JSON 백업 버튼으로 C:\ProjectLegend\backups\legend_m1_archive_2026-12-30.json을 내려받는다
.

상단 context.md 복사 버튼으로 추출된 마크다운을 C:\ProjectLegend\context\LEGEND_context_latest.md에 덮어쓴다
.

LEGEND_M1_Archive.html

폴더 구조 고정:

Directory tree
Tree
코드
C:\ProjectLegend\
Copy path
inbox\raw\
AI 대화·상담 원본(.md, .txt) — 절대 수정 안 함
Copy path
context\
타 AI 전달용 최신 요약본(context.md)
Copy path
backups\
일자별 JSON / DB 스냅샷
Copy path
modules\
M1_Archive.html, prototype.html, schema.sql
Copy path
attachments\
문서·이미지·음성 + 해시 매니페스트
Copy path
2. 프로젝트 진행 지침 및 운영 프로토콜
A. 기록·출력 프로토콜 (세션 종료 시 3분 루틴)

원본 불변: 대화 로그·메모는 inbox/raw/에만 누적하고, 요약·태그는 DERIVED로 분리한다
.   
PROJECT_LEGEND_통합기획_개념서.docx
+ 1

파일명 규칙: YYYY-MM-DD_<출처AI|채널>_<주제슬러그>.md (예: 2026-12-30_gemini_legend-m1.md).

세션 핸드오프: 다른 AI로 넘어갈 때는 전체 로그 대신 context_latest.md + 직전 결정 3줄만 붙인다.

B. 입력·분류 프로토콜 (현장 마찰 최소화)

무규칙 우선: 급할 때는 문장·형식 신경 쓰지 말고 일단 던진다
.   
LEGEND_M1_Archive.html

접두어 5종만 허용: @인물, ^거점/차종, #유형·상태, ~일정, =금액
.   
LEGEND_M1_Archive.html

거래·상담 종료 코드: outcome(WON/LOST/HOLD/OPEN), loss_reason, question_tag를 붙여 통계 표본을 만든다.

C. 범위·변경 통제 프로토콜 (1인 완주용)

단일 활성 모듈 원칙: 한 번에 한 모듈(현재 M1 → M2 CRM/퀘스트 → M3 장부 → M4 STORE)만 고친다
.   
LEGEND_M1_Archive.html

보류 잠금: 지도 API 연동, 2D/3D 월드 에디터, Android 통화/SMS 자동 수집은 v1.0 이후로 미룬다
.   
PROJECT_LEGEND_통합기획_개념서.docx

추정값 격리: AI가 추정한 성향·기회·요약은 사실·계약·수익 필드에 섞지 않는다
.   
PROJECT_LEGEND_통합기획_개념서.docx

D. 백업·이관 프로토콜

주간 1회 검증: backups/의 JSON/스냅샷을 새 창·별도 폴더에 복원해 누락 여부를 확인한다
.   
PROJECT_LEGEND_통합기획_개념서.docx

DB 승격 기준: M1 JSON 데이터가 50건 이상 쌓이거나 검색 속도가 느려질 때 SQLite(schema.sql + FTS5)로 이관한다
.   
PROJECT_LEGEND_통합기획_개념서.docx
+ 1

3. 실전 체크포인트 (오늘 바로 확인할 것)

브라우저 localStorage만 믿지 말고 오늘 JSON 백업 파일이 C:\ProjectLegend\backups\에 실제 생성됐는지 눈으로 확인한다
.   
LEGEND_M1_Archive.html

다음 AI 세션 열기 전 context_latest.md에서 미확정 가정이나 과도한 기능 제안이 섞여 있지 않은지 30초만 검수한다.

---

### [TURN_15]
결론

Gemini 웹 화면에서 대화 전체를 한 번에 긁으려면 대화 영역 안쪽에서 Ctrl + A를 쓰지 말고, DevTools 콘솔에서 메시지 컨테이너만 골라 copy()를 실행하거나 — 더 빠르고 안전하게는 — 상단→하단 접힘/스크롤 구간을 나눠 복사한 뒤 .bat/PowerShell로 합치는 것이 가장 깔끔하다. 화면 전체 Ctrl + A는 사이드바·버튼·메뉴 텍스트까지 섞여 원본 아카이브가 더러워진다.

1. 가장 깔끔한 방법: 브라우저 콘솔로 대화 본문만 복사

Gemini 대화 탭에서 F12를 눌러 Console을 연다.

아래 한 줄을 붙여넣고 Enter를 누른다(UI 클래스명이 바뀔 수 있으므로 본문 영역 기준으로 텍스트만 추출).

JavaScript
copy([...document.querySelectorAll('main [data-message-author-role], main message-content, main .conversation-container')].map(el => el.innerText.trim()).filter(Boolean).join('\n\n---\n\n'))

빈 값(undefined 또는 길이가 너무 짧음)이 나오면 main 영역 텍스트를 fallback으로 복사한다.

JavaScript
copy(document.querySelector('main')?.innerText || '')

메모장이나 VS Code에 Ctrl + V 후 C:\ProjectLegend\inbox\raw\2026-12-30_gemini_legend.md로 저장한다.

2. 콘솔이 막히거나 UI가 꼬일 때: 수동 분할 복사 + 병합

긴 스레드는 렌더링이 지연될 수 있으므로 맨 위 첫 질문부터 스크롤을 내리며 2~3구간으로 나눠 복사한다.

C:\ProjectLegend\inbox\raw\parts\에 part1.txt, part2.txt로 저장한 뒤 PowerShell로 합친다.

PowerShell
Get-Content C:\ProjectLegend\inbox\raw\parts\*.txt | Set-Content -Encoding UTF8 C:\ProjectLegend\inbox\raw\2026-12-30_gemini_legend.md

3. 복사 직후 30초 검수

파일 첫 줄이 내 첫 질문인지, 끝 줄이 방금 전 답변인지 확인한다.

좌측 메뉴·계정 이름·새 채팅 같은 UI 잡음이 섞였으면 상단/하단만 잘라내고 본문 중간은 수정하지 않는다.

그다음 LEGEND_M1_Archive.html에 붙여넣고 JSON 백업과 context.md 복사를 진행한다
.   
LEGEND_M1_Archive.html

---

### [TURN_16]
Your ZIP file is ready

LEGEND_Chat_Exporter_v0.1
 ZIP 
결론

콘솔(F12)을 매번 여는 대신 팝업 버튼 하나로 현재 AI 대화 본문만 Markdown으로 복사하거나 .md 파일로 내려받는 최소 크롬 확장프로그램(LEGEND_Chat_Exporter_v0.1.zip)을 만들었다. 백그라운드 서버나 외부 전송 없이 activeTab·scripting·downloads 권한만 쓰므로 가볍고 안전하다.

포함 구성

manifest.json: MV3 최소 권한 설정

popup.html: MD 복사, .md 저장 2버튼 팝업 UI

popup.js: Gemini·ChatGPT·Claude 계열 대화 턴 셀렉터 우선 추출(실패 시 main fallback), URL·시각·턴 수 헤더 자동 부착

설치 및 사용법

LEGEND_Chat_Exporter_v0.1.zip 압축을 푼다.

Chrome 주소창에 chrome://extensions 입력 → 우측 상단 개발자 모드 ON.

압축해제된 확장 프로그램을 로드합니다 클릭 → 압축 푼 폴더 선택.

대화 탭에서 아이콘 클릭 → MD 복사로 LEGEND_M1_Archive.html에 바로 붙여넣거나,  .md 저장으로 Downloads\inbox_raw\YYYY-MM-DD_제목.md로 저장한다
.   
LEGEND_M1_Archive.html

주의사항

웹 AI 화면은 DOM 구조가 자주 바뀌므로, 턴 구분 셀렉터가 맞지 않으면 자동으로 main 본문 fallback으로 추출한다.

긴 스레드에서 아직 렌더링되지 않은 상단 구간이 있다면 먼저 위로 스크롤해 펼친 뒤 실행해야 한다.