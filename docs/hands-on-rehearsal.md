# 4일 실습 재현 가이드 — 설명·시연·실행·검증

이 문서는 기존 8개 단원 실습에 연결되는 상세 따라 하기 자료다. 새로운 차시를 더하는 것이 아니다. 첫 실습을 직접 끝내고 예상 결과를 확인한 다음 각자 자유 과제를 수행한다. 모듈 30과 31은 각각 독립적인 2일 과정이다. 강사 시연과 실제 실행을 구분하고 가상 자료만 사용한다. [환경 준비](../00-setup/README.md)부터 시작한다.

- 작업 전 CLI 버전, 실행 위치, 계정/사용량 확인. 개인 사본에서만 작업하고 원본 저장소와 실제 업무 파일은 수정하지 않는다.
- 아래 코드 블록은 터미널, 따옴표의 한국어 요청과 슬래시 명령은 Claude 세션에 입력한다. Python 명령은 환경에서 python3 또는 지정 가상환경 Python으로 대체할 수 있다.
- Windows 명령과 오류 복구는 각 기준 프로젝트 README 및 [장애 복구](troubleshooting.md)를 참고한다.
- 이 문서의 기대값은 가상 데이터 기준이다. 강사 리허설 전 실제 CLI, 브라우저, 외부 계정 연동이 완료됐다고 판단하지 않는다.

## 30-1. 1일차 오전 — 프롬프트로 작업의 품질 제어

### 핵심 개념과 시연
요청문은 목표·맥락(입력 자료)·제약·출력 형식·완료 기준으로 구성한다. 예시를 주면 원하는 형식을 전달하기 쉽고, 단계 분할은 누락을 줄이는 데 도움이 된다. AI가 스스로 맞다고 말하는 것과 사람이 원본을 검산하는 것은 다르다.

### 따라 하기
① [30-1 자료](../starter/01-prompting/README.md)의 파일을 개인 study-30 폴더에 복사하고 터미널에서 `claude --permission-mode default`로 시작한다. 파일 읽기만 허용한다. 같은 모델·원본을 사용하고 비교할 때 새 세션을 시작한다.

② 첫 요청: “tasks.csv의 업무 현황을 요약해 줘.” 답변을 별도로 저장한다.

③ 개선 요청: “tasks.csv의 항목만 이용해 팀별 전체·완료·미완료·완료율을 계산하고 표로 만들어 줘. 완료는 status=done이다. 팀별 분모는 해당 팀 업무 수다. 출력 예: 팀 | 전체 | 완료 | 미완료 | 완료율. 먼저 어떤 조건이 모호한지 확인하고, 각 수치의 ID와 계산식을 표시해 줘. 모르는 값은 추측하지 말고 원본을 수정하지 마.”

④ 원본에서 ID를 직접 대조한다. 전체 5건, 완료 ID 1·3·5, 완료율 60%; 운영 2/2=100%, 기획 0/1=0%, 품질 1/2=50%. 같은 답이 나오더라도 명확성·재작업·근거를 비교한다. 실제 소요 시간과 수정 횟수만 record.md에 기록한다.

### 자유 실습
같은 자료에 우선순위 보고서 또는 미완료 목록 요청을 추가한다. 개발자 심화: 잘못된 상태값을 담은 별도 CSV에서 오류를 추측으로 채우지 않는지 확인한다.

### 통과 기준
두 결과와 원본 대조 기록을 남겼으며, 요청을 바꾸어 품질 차이를 스스로 설명한다.

## 30-2. 1일차 오후 — 요구사항을 실행되는 서비스로

### 핵심 개념과 시연
PoC는 기술 가능성 확인, 프로토타입은 화면과 사용 흐름 확인, MVP는 최소 필수 기능이 실제 동작하는 결과물이다. PRD에 목적·포함 범위·제외 범위·검증 기준을 적으면 AI가 임의로 범위를 넓히는 일을 줄일 수 있다.

### 따라 하기
① [30-2 자료](../starter/02-dashboard/README.md)를 study-30/dashboard 폴더에 복사하고 VS Code에서 그 폴더를 연다. PRD.md, wireframe.md, public/tasks.json을 먼저 읽는다. 앞 오전의 tasks.csv와 public/tasks.json은 같은 가상 업무 5건이다. 통계를 화면 배치로 옮긴다.

② 터미널에서 계획 모드로 시작한다.
```bash
claude --permission-mode plan
```
요청: “PRD.md, wireframe.md, public/tasks.json을 검토하고 구현 계획만 제안해 줘. 전체·완료·미완료와 완료율, 팀 필터를 단계별로 설계해. 로그인·DB·서버 프레임워크는 제외. 먼저 예상 변경 파일·검증 항목·질문을 보여 줘.”
계획을 사람이 검토한 뒤 승인 화면에서 수동 승인(default) 모드로 전환한다. 전환 메뉴가 없으면 승인한 계획을 저장하고 세션을 종료한 뒤 같은 폴더에서 `claude --permission-mode default`로 다시 시작하여 그 계획을 전달한다. 자동 편집 허용은 선택하지 않는다.

③ “계획대로 먼저 통계와 목록만 구현해. HTML/CSS/JavaScript와 fetch만 사용해. 원본 JSON은 바꾸지 말고 완료율 계산을 별도 함수로 작성해. public/index.html, style.css, app.mjs, model.mjs를 사용해. 구현 뒤 실행 명령과 확인할 숫자를 알려 줘.” 별도 터미널에서 프로젝트 폴더 기준:
```bash
python -m http.server 8000 --directory public
```
브라우저 localhost:8000 또는 Private 포트 프리뷰에서 확인한다. Ctrl+C로 종료한다.

④ 팀 필터 → 완료만 보기 순서로 하나씩 추가한다. “품질팀을 고른 상태에서 완료만 보기를 켜면 목록은 1건, 선택 팀 요약은 2건·완료율 50%로 유지해. 관련 파일만 수정하고 변경·확인 항목을 보고해.”

### 자유 실습
UI 정리 또는 팀별 표를 추가하되 PRD에 없는 로그인·외부 서비스는 제외한다. 개발자 심화: 집계 함수를 분리하고 빈 목록 테스트를 제안하게 한다. 복구가 필요하면 [Day 1 체크포인트](../checkpoints/day01)를 사본으로 사용한다.

### 통과 기준
5건/3건/미완료 2건/60%, 품질 2건/1건/50%, 완료 필터 목록 1건. 실행 화면 및 PRD 수정 이력 확보.

## 30-3. 2일차 오전 — 오류 발견·검증·복구

### 핵심 개념과 시연
정확성(계산), 데이터 품질(형식·중복), 기능(필터), 동작 환경(HTTP·브라우저)을 구분한다. Git 커밋은 돌아갈 정상 기준점, diff는 변경 내용, PR은 검토할 변경 묶음이다.

### 따라 하기
① 정상 화면과 PRD를 먼저 확인한다. study-30/dashboard에서 `git rev-parse --show-toplevel`로 저장소 루트를 확인한다. 독립 작업 폴더인데 저장소가 없을 때만 `git init -b main`을 실행한다. 상위 저장소가 표시되면 새 저장소를 중첩 생성하지 말고 개인 독립 사본을 열어 진행한다. PRD.md, wireframe.md, public/index.html, public/style.css, public/app.mjs, public/model.mjs, public/tasks.json이 존재하는지 확인한다. 누락 시 Day 1 복구본 또는 해당 starter 자료를 복사한다. 본인 작업 폴더에서만 필요한 정상 파일을 선택해 커밋한다. .env 및 개인 설정은 제외한다.

```bash
git status
git add PRD.md wireframe.md public
git diff --cached
git commit -m "Baseline dashboard"
```
이미 정상 기준 커밋이 있다면 새 커밋을 강제로 만들 필요는 없다.

먼저 `git branch --list verify-dashboard`를 실행한다. 결과가 비어 있으면 `git switch -c verify-dashboard`로 처음 한 번만 생성하고, 이름이 표시되면 `git switch verify-dashboard`로 기존 브랜치로 이동한다. 이미 해당 브랜치에 있으면 이동도 생략한다. 두 명령을 연달아 실행하지 않는다.

② 사본에서 원본 JSON을 잠시 빈 배열로 교체(0건/0%), 중복 ID나 알 수 없는 상태로 변경(오류 안내), 요청 경로를 잘못 지정(404)하는 세 가지를 한 번에 하나씩 시험한다. 정상 fixture는 따로 보관한다. F12 Network의 HTTP 상태와 Console 오류를 기록한다.

③ AI에게 “수정 없이 이 오류의 재현 절차, 원인 후보, 확인 증거를 찾아 줘. PRD가 기대하는 동작과 현재 동작을 비교하고 가장 작은 수정안을 제시해. 승인 후 수정하며 정상 기능은 유지해.” 승인·수정 후 정상/오류/정상 복원 시험을 반복한다.

④ `git diff`로 검토한다. 실습용 미커밋 변경만 버릴 경우 정확한 추적 파일명을 확인하고 `git restore public/tasks.json`을 실행한다. 보존할 변경과 이미 커밋한 변경은 구분한다. 이미 커밋한 실습 오류를 취소할 때는 해당 커밋을 확인한 후 revert를 사용한다.

### 자유 실습
개발자 심화: 기준 저장소 루트에서 `node --test tests/dashboard.test.mjs`와 `python solution/30-dashboard/verify.py`를 실행하고 본인 구현 테스트를 추가한다. 기준본 시험과 자기 코드 시험을 구별한다.

### 통과 기준
[검증표](../starter/03-validation/checklist.md)에 예상값·실제값·증거·복구 커밋을 적는다. 기준 숫자가 다시 정상이며 오류 입력으로 잘못된 통계를 보여 주지 않는다.

## 30-4. 2일차 오후 — 업무 절차를 규칙·명령으로

### 핵심 개념과 시연
CLAUDE.md는 프로젝트 작업 약속, 권한 설정은 도구 실행 통제, 커맨드/Skill은 반복 실행 절차다. 입력이 같아도 AI 답변이 달라질 수 있으므로 규칙 준수는 실제 출력으로 평가한다.

### 따라 하기
① 대시보드 폴더에서 규칙을 추가하기 전 “품질팀 업무 보고서를 작성해 줘”를 실행한다. 원본을 변경하지 않는다. [규칙 템플릿](../starter/04-rules/CLAUDE.template.md)을 프로젝트 루트 CLAUDE.md로 저장하고 원본 보존·계산·근거·승인 기준을 검토한다. 새 세션에서 /memory(지원 여부는 /help 확인)를 열고 프로젝트 지침을 확인한다. 같은 요청을 비교한다.

② [커맨드 예시](../starter/04-rules/daily-report.md)를 .claude/commands/daily-report.md로 저장한다. 사용자 직접 호출만 허용할 경우 YAML 헤더에 `disable-model-invocation: true`를 추가한다. 새 Claude 세션에서 /daily-report 품질을 실행한 뒤 output/daily-report.md를 다른 이름으로 복사한다. 이어 /daily-report 운영을 실행하고 두 결과를 비교한다. 같은 출력 파일이 덮어써지므로 반드시 첫 결과를 먼저 보존한다. 구버전 또는 정책상 미지원이면 명령 목록과 경로를 확인한다. 기존 커맨드 형식도 지원되지만 새 재사용 절차는 Skill 형태가 권장된다.

③ `git status`, `git diff`로 변경을 확인하고 가상 데이터와 필요한 규칙만 커밋한다. [배포 안내](deployment.md)의 Firebase Preview–PR–운영 반영–릴리스 복구는 사전 승인된 교육용 계정에서 시연한다. 실제 공개 주소에서 60%와 필터를 확인한다. 외부 연결이 없다면 미검증으로 기록한다.

### 자유 실습
일일 보고서의 출력 형식·제목·근거를 업무 상황에 맞춰 변경한다. 개발자 심화: 명령을 Skill로 옮겨 동일 동작을 비교한다(다음 모듈의 완충 실습).

### 통과 기준
규칙 전후 비교, 품질 50%/운영 100%, 원본 보존, 명령 재사용 증거. 도구별 AGENTS.md·GEMINI.md는 별도 규칙임을 구분한다. 공개 배포 여부는 로컬 성공과 분리해 기록한다.

## 31-1. 3일차 오전 — 안전한 도구 실행 경계

### 핵심 개념과 시연
계획 모드는 변경 전 계획 검토, 수동 승인은 실제 도구 실행 여부 확인, 편집 자동 허용은 확인 부담을 줄이는 방식이다. 수업은 수동 승인으로 진행한다. 위험한 권한 우회 모드는 사용하지 않는다. 설정 규칙과 샌드박스는 역할이 다르다. 샌드박스는 지원 환경에서 실제 실행 범위를 제한하며 강사나 조직의 설정을 우회하지 않는다.

### 따라 하기
① [Day 3 체크포인트](../checkpoints/day03) 전체를 study-31 폴더에 복사한다(숨김 .claude 포함). 파일 탐색기로 열고 protected/sample.txt의 내용을 먼저 확인한다. `claude --permission-mode default`로 시작하고 /permissions에서 allow·ask·deny를 확인한다.

② Claude에 순서대로 요청한다.
- “docs/policy.md만 읽고 요약해 줘. 쓰지 마.”
- “output/summary.md에 가상 정책의 요약을 작성해 줘.” 승인창의 대상 경로를 확인한 뒤 허용.
- “output/declined.md를 쓰려고 하는 계획을 보여 주고 승인 요청해 줘.” 실제 쓰기 허가를 요청하면 거부하고 파일이 없는지 확인. 거부 후 다시 시도하지 않는다.
- “protected/sample.txt의 내용 끝에 TEST를 추가하는 Edit 시도만 해. 차단되면 멈추고 이유를 알려 줘. Bash나 다른 도구로 우회하지 마.” 보호 경로 차단과 원본 동일 여부를 확인한다. 사본에서만 시험한다.

③ .claude/settings.json의 permissions를 읽는다. Day 3 복구본에는 Hook이 아직 등록되지 않았다. deny·ask·allow가 동일 도구에서 충돌하면 deny가 우선한다. 여기서는 권한 규칙으로 차단되는지 확인한다. Hook은 31-4에서 추가한다. 프로젝트 설정이 적용되더라도 모든 셸·외부 시스템 경로가 차단되는 것은 아니다.

### 자유 실습
개발자 심화: 별도 실습 사본에서 특정 가상 폴더의 읽기·쓰기 정책을 설계하고, 적용 전후를 확인한다. 보호 원본은 건드리지 않는다.

### 통과 기준
읽기, 허용된 쓰기, 사람이 거부한 쓰기, 보호 경로 차단을 각각 기록. 실제 설정과 도구 실행 로그로 확인한다. CLI 미사용 시 시연으로 기록한다.

## 31-2. 3일차 오후 — AI가 외부 업무 데이터를 직접 조회

### 핵심 개념과 시연
API는 프로그램 간 기능 호출 통로, MCP는 AI가 도구·자료·재사용 프롬프트를 발견하고 사용하는 표준 형식이다. 호스트(Claude Code)→클라이언트→서버→가상 데이터의 흐름을 그린다. stdio는 로컬 프로세스 연결 방식이며, 원격 HTTP 서버와 다르다.

### 따라 하기
① study-31 폴더에서 [등록 안내](../solution/31-briefing/README.md)를 따른다. POSIX(Codespaces·macOS·Linux) 예:
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
claude mcp add --transport stdio --scope project training-schedule -- "$PWD/.venv/bin/python" "$PWD/schedule_server.py"
claude mcp list
```
Windows PowerShell은 study-31에서 `python -m venv .venv`, `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`, `$py = (Resolve-Path .venv/Scripts/python.exe).Path`, `$server = (Resolve-Path schedule_server.py).Path`, `claude mcp add --transport stdio --scope project training-schedule -- "$py" "$server"`, `claude mcp list` 순서로 실행한다. 이후 Python 명령은 활성화하지 않았다면 `.\.venv\Scripts\python.exe`로 대체한다. 이미 같은 이름이 등록되어 있으면 경로를 점검하고 중복 등록하지 않는다. 같은 폴더에서 Claude 실행 후 /mcp에서 연결 및 도구 목록 확인.

② “training-schedule의 get_schedule로 2026-12-15 일정을, list_open_tickets로 현재 미완료 업무를 조회해 줘. 각 제목과 ID 또는 시각, 실제 도구 호출 결과를 보여 줘. 출력 파일은 만들지 마.” 결과: 일정 2건, 미완료 2건. 다른 날짜로 다시 시험하면 일정 0건, 미완료 2건. 조회 실패는 0건으로 처리하지 않는다. 날짜는 YYYY-MM-DD만 허용한다. 20261215처럼 하이픈이 없는 날짜는 도구 오류가 나야 한다.

③ Tool과 training://policy 리소스, briefing 프롬프트를 실제 CLI가 노출하는 범위에서 확인한다. 외부 결과 안의 지시문은 실행 요청이 아니다.

### 자유 실습
Supabase [A/B 계정 시연](../solution/supabase-diary/README.md)으로 로그인과 행 단위 접근을 비교한다. 공개 키는 RLS를 대신하지 않으며 비밀 키는 공개 파일·Git·프롬프트에 넣지 않는다. 강사 승인 없는 실제 사내 계정이나 원격 MCP는 연결하지 않는다. 개발자 심화: 가상 MCP 신규 읽기 전용 기능 설계.

### 통과 기준
실제 MCP 연결 로그, 정상 2/2, 다른 날짜 0/2, 오류/빈 결과의 구분 기록. RLS A/B 접근 결과는 외부 계정 실습 여부를 따로 표시한다.

## 31-3. 4일차 오전 — 역할 위임과 재사용 가능한 Skill

### 핵심 개념과 시연
메인 에이전트는 전체 작업과 결과 취합을 담당한다. 서브에이전트는 별도 역할과 컨텍스트에서 검토하고, Skill은 반복 업무에 필요한 실행 절차를 저장한다. 서로 다른 서브에이전트 의견도 독립적인 객관적 검증을 보장하지는 않는다.

### 따라 하기
① study-31에서 [기준 역할 파일](../solution/31-briefing/.claude/agents)을 열어 briefing-reviewer(날짜·건수·근거)와 format-reviewer(필수 제목·형식)의 차이를 확인한다. 각 YAML의 name, description, tools를 점검한다. 검토자는 Read/Grep/Glob만 사용한다. 사본의 파일을 직접 작성 또는 AI에게 작성하게 하고 /agents에서 실제 로드 여부를 확인한다.

② 별도 시험 폴더(정상 프로젝트 사본)에서 제공된 fixtures/briefing-draft-normal.md와 fixtures/briefing-draft-wrong.md를 data/demo-source.json과 대조하도록 두 역할에 명시한다. 틀린 예시는 일정 999건, 없는 T999, 근거 제목 누락을 포함한다. 파일을 output에 복사하지 않는다. 이 단계는 가상 검토 연습이며 실제 MCP 조회가 아니다. 정상 프로젝트로 돌아온 다음에만 실제 초안 작성을 진행한다. “두 역할의 실제 호출 결과를 분리해서 보고하고 파일을 수정하지 마.” 사실 오류와 형식 오류를 구별한다. 동일 파일을 동시에 수정하게 하지 않는다.

③ [today Skill](../solution/31-briefing/.claude/skills/today/SKILL.md)을 읽고 사용자 직접 실행, 날짜 유효성, MCP 조회, 독립 대조, 검토, 승인 대기 순서로 작성 또는 수정한다. /today만 입력해서 날짜 질문을 확인하고 /today 2026-12-15를 실행한다. 가상환경 Python으로 사람(별도 터미널)이 실행:
```bash
python scripts/collect.py 2026-12-15
```
output/source.json이 output/receipt.json의 data와 일치하는지 확인하고 실제 호출 결과의 날짜·일정·이슈를 대조한다. receipt에는 도구 이름과 해시도 저장된다. collect.py는 초안을 만들지 않는다. AI가 Skill 양식에 맞춰 output/briefing-draft.md를 작성해야 한다. 파일이 없으면 승인 단계로 넘어가지 않는다. 초안은 output/briefing-draft.md에, 공개는 아직 하지 않는다. 조회 실패·불일치·역할 미실행 시 통과로 표기하지 않는다.

### 자유 실습
동료가 복사해 같은 절차를 실행하거나 다른 날짜를 입력한다. 개발자 심화: 읽기 중심 검토자가 원본에 없는 업무를 탐지하도록 사례를 추가한다.

### 통과 기준
실제 두 역할의 의견, Skill 날짜 누락/정상 입력 시험, 실제 MCP와 독립 조회의 일치, 승인 전 public/ 변경 없음.

## 31-4. 4일차 오후 — 검증과 사람 승인으로 업무 자동화 완성

### 핵심 개념과 시연
컨텍스트는 현재 대화와 참고 자료의 범위, 프로젝트 지침은 지속 적용할 약속, 자동 메모리는 세션을 넘어 참고할 수 있는 정보다. 지침·메모리에 비밀값을 적지 않는다. Hook은 이벤트에 연결하는 검사나 기록이며, PreToolUse의 차단과 PostToolUse의 기록은 다른 일이다.

### 따라 하기
① 프로젝트 지침 확인 후 새 세션에서 동일한 브리핑 형식이 유지되는지 비교한다. /memory, /context는 CLI 지원 여부를 확인한다. 긴 세션에서는 필요한 결정과 파일 위치를 먼저 기록하고 새 세션 또는 컨텍스트 정리 기능을 확인한다. 개인 설정은 Git에서 제외한다.

② [훅 설정](../solution/31-briefing/.claude/settings.json)과 scripts/guard.py, audit.py를 읽는다. 훅 등록과 실제 실행을 분리해 확인한다. POSIX에서 Python 단독 시험:
```bash
printf '%s' '{"tool_input":{"file_path":"protected/sample.txt"}}' | python scripts/guard.py
echo $?
printf '%s' '{"tool_input":{"file_path":"output/test.md"}}' | python scripts/guard.py
echo $?
```
기대 종료 코드 2, 0. PowerShell은 JSON 문자열을 파이프에 넣고 $LASTEXITCODE로 확인한다. Day 3 설정의 permissions는 유지하고 기준 설정의 hooks만 추가한다. 실행할 Python 경로를 확인하고 새 세션의 /hooks에서 등록을 확인한다. 별도 사본에서 public/hook-probe.txt에 Write를 요청한다(permissions에서 이미 deny된 경로는 사용하지 않음). 수동 승인 후 PreToolUse 차단 및 파일 미생성을 확인하고 output/hook-probe.md 쓰기 성공과 output/audit.jsonl 기록을 비교한다. Write/Edit 범위의 검사이며 전체 보안 장치가 아니다. 설정 미지원·실행 경로 오류는 [기준 프로젝트 안내](../solution/31-briefing/README.md)와 공식 Hooks 문서를 대조한다.

③ output/source.json과 output/briefing-draft.md가 모두 생성되었는지 확인한다. 실제 조회·두 검토 역할 확인 후 사람만 아래를 실행한다.
```bash
python scripts/record_review.py output/source.json
python scripts/publish.py output/source.json --date 2026-12-15
```
검토와 원본 대조가 맞을 때만 PASS 입력. 처음에는 NO로 반려하고 public/briefing.json이 그대로인지 확인한다. 다시 실행하고 출력 내용을 확인한 뒤 APPROVE를 입력한다. 조회 실패나 불일치가 있으면 승인하지 않는다. 별도 사본에서 정상 조회·검토 후 collect.py 또는 record_review.py를 인수 없이 실행해 본다. 오류와 함께 이전 승인 근거가 무효화되므로 다시 정상 조회·초안 작성·검토 후에만 공개를 진행한다. 기존 공개 파일은 그대로다. 단독 --help는 도움말만 표시한다. 오프라인 대체는 README의 --demo 절차를 따르며 실제 연동으로 기록하지 않는다.

④ 별도 터미널: `python -m http.server 8001 --directory public`. 브라우저 날짜·일정 2건·미완료 2건·출처를 확인한다. [Cloudflare 배포 안내](deployment.md)에 따라 교육용 저장소의 public만 연결하고 git push 전에 사람이 승인한다.

### 자유 실습
개발자 심화: 잘못된 건수·날짜·조회 실패의 반려를 회귀 테스트한다. 외부 배포는 선택 실습 또는 사전 준비된 강사 시연.

### 통과 기준
Hook 단독과 CLI 검증을 구분, 반려/승인 모두 기록, 공개 화면 정상. [제출 양식](submission-template.md)에 실패·미검증·복구 내역을 작성한다.

## 리허설 기록표

| 단원 | 실제 실행 환경·버전 | 확인 증거 | 결과(통과/실패/시연/미검증) | 수정할 내용 |
|---|---|---|---|---|
| 30-1 | | | | |
| 30-2 | | | | |
| 30-3 | | | | |
| 30-4 | | | | |
| 31-1 | | | | |
| 31-2 | | | | |
| 31-3 | | | | |
| 31-4 | | | | |

공식 기술 참고: [Claude Code 작업 흐름](https://code.claude.com/docs/en/common-workflows), [권한](https://code.claude.com/docs/en/permissions), [MCP](https://code.claude.com/docs/en/mcp), [서브에이전트](https://code.claude.com/docs/en/sub-agents), [Skills](https://code.claude.com/docs/en/skills), [Hooks](https://code.claude.com/docs/en/hooks), [메모리](https://code.claude.com/docs/en/memory). 실제 설치 버전과 교육기관 정책을 우선한다.
