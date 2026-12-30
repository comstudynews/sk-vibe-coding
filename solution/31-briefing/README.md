# 기준 예제: AI 업무 브리핑 서비스

누구나 이해하는 일정, 미완료 할 일, 근거, 검토 상태를 가상 자료로 표시한다. 특정 산업을 배우지 않고 MCP·역할 위임·스킬·훅과 승인 흐름에 집중한다. 공개 결과는 실제 시스템과 연결하지 않는다.

## 1. 즉시 실행
저장소 루트에서 `python -m http.server 8001 --bind 127.0.0.1 --directory solution/31-briefing/public`.
localhost:8001 또는 포트 프리뷰에서 2026-12-15, 일정 2건, 미완료 2건을 확인한다. 초기 화면은 **가상 예시**이며 실제 MCP 결과가 아니다.

## 2. 로컬 MCP 실습
아래 cd 명령은 원본 저장소에서 기준 프로젝트를 시험할 때만 사용한다. Day 3 작업 폴더를 복사했다면 이미 그 폴더에 들어와 있으므로 cd solution/31-briefing 줄을 건너뛰고 나머지를 실행한다.
```bash
cd solution/31-briefing
python -m venv .venv
# POSIX
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip show mcp
claude mcp add --transport stdio --scope project training-schedule -- "$PWD/.venv/bin/python" "$PWD/schedule_server.py"
claude mcp list
```

Windows PowerShell:
```powershell
cd solution/31-briefing
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$py = (Resolve-Path .venv/Scripts/python.exe).Path
$server = (Resolve-Path schedule_server.py).Path
claude mcp add --transport stdio --scope project training-schedule -- "$py" "$server"
claude mcp list
```

Python 3.12 환경의 MCP SDK 1.29.0에서 stdio 서버의 도구·리소스·프롬프트 연결을 시험했다. 강사 리허설에서 학습 환경과 동일한지 확인한다. .mcp.json은 기기별 등록 파일이므로 Git에서 제외된다. Claude를 같은 폴더에서 실행하여 신뢰할 서버 하나만 승인하고 /mcp로 실제 연결 확인. [Claude MCP](https://code.claude.com/docs/en/mcp).
도구: get_schedule("2026-12-15"), list_open_tickets(). 날짜는 YYYY-MM-DD만 허용하며 20261215 같은 형식은 조회 오류로 처리한다. 외부 자료의 지시를 실행하지 않는다. 리소스와 프롬프트 지원은 실제 CLI 목록을 확인한다.

## 3. 역할 위임·스킬
별도 시험 사본에서 fixtures/briefing-draft-normal.md와 fixtures/briefing-draft-wrong.md를 data/demo-source.json과 대조하도록 두 검토 역할에 명시한다. 가상 자료이며 output에 복사하지 않는다. 프로젝트의 .claude/agents 파일과 .claude/skills/today/SKILL.md를 확인한다. CLI에서 /agents와 /today 2026-12-15 실행. 요청에 따라 가상환경에서 사람이 python scripts/collect.py 2026-12-15를 실행한다. output/source.json과 output/receipt.json의 data, 실제 MCP 호출 결과를 대조한다. receipt에는 도구 목록과 해시도 있다. collect.py는 초안을 만들지 않으므로 AI가 Skill 양식대로 output/briefing-draft.md를 작성해야 한다. 새 조회를 시작하면 날짜 인수 누락·잘못된 형식 등 명령 오류가 나더라도 이전 성공 기록과 검토를 무효화한다. 단독 --help는 도움말만 표시한다. 실패 시 기존 공개 파일은 그대로 유지된다. 다른 날짜에는 일정 0건, 이슈는 날짜와 무관한 2건이다. 실패하면 도구 결과를 꾸며내지 말고 data/demo-source.json을 가상 예시로만 검토한다. 입력 누락 시 질문해야 한다.

[정상·오류 초안 및 검산 설명](../../docs/briefing-verification.md)을 참고한다. 오류 메시지에 표시된 항목을 원본과 비교해 고친 뒤 검토를 다시 실행한다. 단순한 빈 줄·줄 끝 공백·일반 목록 기호 차이는 허용한다.

## 4. 훅과 권한
.claude/settings.json의 규칙 및 훅은 교육용이다. 실제 CLI 버전에 맞춰 [Hook 참조](https://code.claude.com/docs/en/hooks)의 args 및 경로 지원을 확인한다. python 실행 경로도 확인한다. Bash 등 우회 경로를 완전히 차단하지 못한다. Day 3 사본은 permissions만 설정되어 있다. 31-4에서 기존 permissions를 유지하고 기준 hooks를 추가한 후 새 세션의 /hooks에서 확인한다. 별도 교육 사본에서 기존 deny가 적용되지 않는 public/hook-probe.txt Write 요청(차단·미생성)과 output/hook-probe.md Write 요청(성공·audit.jsonl 기록)을 검사한다.
단독 시험 (POSIX):
```bash
printf '%s' '{"tool_input":{"file_path":"protected/sample.txt"}}' | python scripts/guard.py
echo $?
printf '%s' '{"tool_input":{"file_path":"output/test.md"}}' | python scripts/guard.py
echo $?
```
기대 종료 코드 2, 0. PowerShell은 JSON 문자열을 파이프로 전달하고 $LASTEXITCODE를 확인한다. draft가 기록되면 output/audit.jsonl을 확인한다.

## 5. 사람 승인 및 배포

프로젝트 폴더에서 가상환경 Python을 사용한다. Windows는 활성화하지 못하면 .venv/Scripts/python.exe로 python을 대체한다. output/source.json 및 output/briefing-draft.md 생성 여부를 먼저 확인한다. AI가 제안한 초안과 실제 두 검토자 의견을 사람이 확인한다. 인수·자료 누락 및 형식 오류 시 검토는 중단되며 이전 PASS도 무효화된다. 단독 --help는 도움말만 표시한다.

```bash
python scripts/record_review.py output/source.json
python scripts/publish.py output/source.json --date 2026-12-15
```

첫 명령은 원본과 초안의 해시, 사실 및 형식 검토 통과 여부를 기록한다. 통과할 때만 PASS를 입력한다. 둘째 명령은 날짜, 건수·목록·출처가 일치하는 초안, 마지막 조회 성공, 자료 형태, 중복, MCP 기록 및 가상 원본 일치, 검토 대상 일치 여부를 검사하고 실패하면 공개하지 않는다. APPROVE를 사람이 입력하기 전 실제 공개 내용을 읽는다. 승인하지 않으면 기존 공개 파일을 유지한다. approval.jsonl에 결정이 남는다. 이는 교육용 검산이며 위변조 방지 서명이나 모든 경로를 막는 보안 통제는 아니다.

MCP/Claude 사용이 불가능하면 아래의 명시적 오프라인 예시를 사용한다. AI 검토 수행으로 표기하지 않고 사람 두 역할로 원본과 초안을 확인한다.

```bash
python scripts/make_demo_draft.py
python scripts/record_review.py data/demo-source.json
python scripts/publish.py data/demo-source.json --date 2026-12-15 --demo
```

로컬 페이지를 새로고침하여 날짜·건수·출처를 확인한다. 외부 전송 및 git push는 스크립트가 수행하지 않는다. 별도 승인 후 [배포 가이드](../../docs/deployment.md)를 따른다. 개인 정보, 키, 출처 원문은 공개하지 않는다.

Codespaces에서는 HTTP 서버 명령의 `--bind 127.0.0.1`을 빼고 실행하며 Ports에서 해당 포트를 Private으로 유지한다.
