# 8개 실습 단계 — 학습자용
수업 목표는 업무 지식이 아니라 AI에 요구하고 검증하며 안전하게 실행하는 능력이다. HTML/CSS/JavaScript와 가상 JSON만 쓴다. 새 프로젝트마다 작업 폴더를 확인하고, 아래 자연어 요청은 Claude 세션에 입력한다. 명령은 터미널 입력이다. 각 결과와 오류 증거는 제출 양식에 남긴다.

## 30-1 — 프롬프트의 구조
- 개념: LLM은 언어 모델, 에이전트는 모델과 도구/반복 실행/피드백을 결합한 방식이다. 컨텍스트는 현재 모델이 참고하는 정보의 범위다. CSV는 표, JSON은 구조화된 객체, Markdown은 문서다.
- 준비: [설치 안내](../00-setup/README.md), starter/01-prompting. 탐색기에서 tasks.csv 열기, 헤더와 실제 행을 확인한다.
- ① A0 짧은 요청 ② A1 목표·맥락·형식·규칙·완료 기준 ③ A2 단계와 질문 ④ A2+B 근거와 검산. 같은 입력/모델, 별도 세션, 각 결과를 구분 기록한다. 초급자는 A0/A2+B 먼저, 나머지는 비교 시연.
- 확인: 분자/분모, 누락·중복, 수정 횟수. 결과가 달라도 정확도 기준은 동일하다. 실패하면 원본 한 행을 직접 읽고 질문을 좁힌다.
- 결과물: record.md 및 자기 방식으로 작성한 프롬프트. 확장: 빈 팀 처리.

## 30-2 — 업무 현황 대시보드
- 개념: MVP는 핵심 기능의 최소 범위, PRD는 목표·입력·기능·제약·완료 조건, 와이어프레임은 배치 설계. 사용자 흐름: 접속 → 전체 요약 → 팀 선택 → 업무 목록. 디자인: 카드 3개, 일관된 상태 색상, 반응형 표.
- 준비: starter/02-dashboard 내용을 개인 프로젝트로 복사. JSON은 수정하지 않는다.
- ① Claude: "PRD와 wireframe을 읽고 계획만 제시해. 코딩은 승인 후." ② "목록과 요약만 구현해. 파일별 역할을 설명해." ③ 터미널: python -m http.server 8000 --directory public ④ 팀 필터 ⑤ 완료만 보기 추가 요청. 브라우저 새로고침.
- 확인: 전체 5/3/60%, 품질 2/1/50%, 품질+완료는 목록 1건/완료율 50%. 오류·빈 배열을 사본에서 시험. 막히면 Day1 체크포인트에서 이어 간다.
- 산출물: PRD, 화면, 기능별 변경 기록. 확장: 접근성·작은 화면.

## 30-3 — 검증·복구
- 준비: 개인 대시보드 폴더, starter/03-validation, verify.py(기준 예제와 별도).
- ① 브라우저 개발자도구 F12 → Network → 새로고침 → tasks.json의 HTTP 200, 잘못된 경로는 404 확인. Console 오류 읽기. ② Claude: "코드 고치지 말고 PRD와 계산을 독립 검산해." ③ "정상·빈 배열·중복 ID 테스트를 작성하고 결과를 설명해." ④ 터미널: python verify.py, git status, git diff, 변경 파일만 git add, git commit. 기능 브랜치 git switch -c improve-filter, 변경 검토. 커밋 취소는 새 이력의 git revert를 사용한다.
- 확인: 계산 일치, 오류 메시지, 이전 버전 비교. 초기 커밋 전 PRD와 verify.py가 실제 있는지 확인한다. 삭제·reset --hard 금지. 파일 없으면 Day2 체크포인트.
- Firebase는 승인된 프로젝트에서 [배포](deployment.md) 시연/개인 실습. 공개 전 가상 데이터만 확인한다.
- 산출물: 검증표, 커밋 ID, 실패와 수정 기록.

## 30-4 — 규칙과 반복 명령
- 준비: 자신의 대시보드 폴더. 규칙 없음 세션에서 동일 요청을 먼저 실행한다.
- ① starter/04-rules/CLAUDE.template.md → CLAUDE.md 복사 ② 새 세션에서 /memory 등 지원 명령 확인 ③ 동일 요청 ④ .claude/commands/daily-report.md 생성 또는 Skill로 구성, /daily-report 품질 실행.
- 확인: 형식/원본 보존/재현성 비교. CLAUDE.md는 지시이지 강제 보안 경계 아님. 명령 미인식 시 폴더와 파일명을 확인하고 새 세션.
- 산출물: 규칙 파일, 실행 증거, 전후 비교.

## 31-1 — 도구와 권한
- 준비: 별도 가상 폴더(starter/05-permissions 또는 Day3). Read, Write/Edit, Bash/PowerShell 도구 역할, 허용/질문/거부 차이. 사용자·프로젝트·로컬 설정 범위, 정책 우선순위.
- ① /permissions 확인 ② 정책 읽기 요청 ③ output/summary.md 쓰기 승인 ④ 별도 쓰기 요청 거부 ⑤ protected/sample.txt 수정 시도(다른 도구 우회 금지) ⑥ 전후 원본 확인.
- 확인: 허용/거절 증거, 보호 파일 불변. CLI 미동작은 시연 및 미확인 기록. Bash는 별도 격리가 없는 경우 파일에 접근할 수 있음을 설명.
- 산출물: 도구/요청/결과/근거 표. 확장: 최소 권한 규칙 비교.

## 31-2 — MCP와 외부 정보
- 준비: Day3 또는 solution/31-briefing, Python 가상환경. MCP는 클라이언트와 서버가 도구·자료·프롬프트를 교환하는 표준. 외부 API와 모델 API의 키를 구분한다.
- ① [등록 절차](../solution/31-briefing/README.md)대로 실제 서버 연결 ② /mcp에서 목록 확인 ③ get_schedule 날짜 2026-12-15 및 list_open_tickets 사용 ④ training://policy 리소스와 briefing 프롬프트 탐색(클라이언트 지원 확인) ⑤ 다른 날짜·잘못된 입력 및 서버 중단 재현.
- 확인: 일정 2, 이슈 2; 다른 날짜 일정 0, 이슈는 날짜 무관. 실패 시 추측 금지.
- 필수 시연: [Supabase 일지](../solution/supabase-diary/README.md) 사용자 A/B 로그인, 자기 행 CRUD, 상대 행의 조회/수정 제한. Auth는 신원, RLS는 행 단위 권한. 공개 anon/publishable 키는 RLS와 함께, service_role/secret은 브라우저 금지. 개인 계정 실습은 사전 승인 시만.
- 산출물: 호출 결과, 실패 기록, Auth/RLS 시연 확인표. 원격 MCP는 선택.

## 31-3 — 역할 위임 및 Skill
- 준비: solution/31-briefing 기준 파일을 별도 프로젝트에서 비교. 메인 에이전트=조정, 사실/형식 검토자=읽기 중심. Skill은 반복 가능한 절차.
- ① 두 agents 파일 목적·도구를 검토 ② today Skill 작성 ③ /today 2026-12-15 → 실제 MCP ④ 사람이 python scripts/collect.py 2026-12-15 실행 → receipt/source 비교 ⑤ draft 작성과 사실·형식 검토자 호출.
- 확인: 날짜·건수·출처, 역할별 의견, 누락 인수 질문. 조회 실패 시 실제 MCP라고 표기하지 않음. output에 기록, 공개 파일 미변경.
- 산출물: source, receipt, briefing-draft 및 역할 의견. 확장: 빈 일정.

## 31-4 — 훅·메모리·사람 승인
- 준비: Day4 기준, 31-3 결과. /memory와 /context 지원 범위, PreToolUse(전 차단) / PostToolUse(후 기록).
- ① guard.py에 보호/허용 경로 입력 → 2/0 확인 ② CLI Write/Edit 실제 호출 및 audit.jsonl 확인 ③ 사람이 원본/초안/검토 의견 확인 후 python scripts/record_review.py output/source.json ④ python scripts/publish.py output/source.json --date 2026-12-15, 처음 반려 → 공개 파일 불변, 재실행 후 승인 ⑤ 로컬 8001 화면 ⑥ 명시적으로 승인한 경우만 GitHub/Cloudflare.
- 연결 실패: 기준 README의 --demo 절차, 사람 검토 역할 연습. 실제 AI/MCP 호출 아님 표시.
- 확인: 날짜, 중복, 위조 출처, 검토 변경, 반려에 공개 중단; 출처·공개 범위 확인. 마지막 검증 시간 확보.
- 산출물: audit/approval 로그(민감정보 제거), 공개 JSON, 화면, 커밋 ID 또는 배포 미확인 기록.
