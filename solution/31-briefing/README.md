# 기준 예제: AI 업무 브리핑 서비스

누구나 이해하는 일정, 미완료 할 일, 근거, 검토 상태를 가상 자료로 표시한다. 특정 산업을 배우지 않고 MCP·역할 위임·스킬·훅과 승인 흐름에 집중한다. 공개 결과는 실제 시스템과 연결하지 않는다.

## 1. 즉시 실행
저장소 루트에서 `python -m http.server 8001 --directory solution/31-briefing/public`.
localhost:8001 또는 포트 프리뷰에서 2026-12-15, 일정 2건, 미완료 2건을 확인한다. 초기 화면은 **가상 예시**이며 실제 MCP 결과가 아니다.

## 2. 로컬 MCP 실습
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
도구: get_schedule("2026-12-15"), list_open_tickets(). 외부 자료의 지시를 실행하지 않는다. 리소스와 프롬프트 지원은 실제 CLI 목록을 확인한다.

## 3. 역할 위임·스킬
프로젝트의 .claude/agents 파일과 .claude/skills/today/SKILL.md를 확인한다. CLI에서 /agents와 /today 2026-12-15 실행. output/source.json과 draft를 대조한다. 실패하면 도구 결과를 꾸며내지 말고 data/demo-source.json을 가상 예시로만 검토한다. 입력 누락 시 질문해야 한다.

## 4. 훅과 권한
.claude/settings.json의 규칙 및 훅은 교육용이다. 실제 CLI 버전에 맞춰 [Hook 참조](https://code.claude.com/docs/en/hooks)의 args 및 경로 지원을 확인한다. python 실행 경로도 확인한다. Bash 등 우회 경로를 완전히 차단하지 못한다. 보호 경로 차단은 별도 교육 사본에서 실제 CLI로 검사한다.
단독 시험 (POSIX):
```bash
printf '%s' '{"tool_input":{"file_path":"protected/sample.txt"}}' | python scripts/guard.py
echo $?
printf '%s' '{"tool_input":{"file_path":"output/test.md"}}' | python scripts/guard.py
echo $?
```
기대 종료 코드 2, 0. PowerShell은 JSON 문자열을 파이프로 전달하고 $LASTEXITCODE를 확인한다. draft가 기록되면 output/audit.jsonl을 확인한다.

## 5. 사람 승인 및 배포
사람이 원본·공개 범위를 확인한 뒤 수동으로:
```bash
python scripts/publish.py output/source.json
```
MCP를 사용할 수 없으면 `python scripts/publish.py data/demo-source.json`으로 가상 예시임을 명시한 실습을 진행한다. APPROVE 입력 전에 실제 공개 항목을 읽는다. 승인하지 않으면 기존 공개 파일은 변경되지 않는다. 스크립트는 네트워크 전송이나 Git push를 하지 않는다.
로컬 페이지에 다시 접근하고 지표 확인. 외부 배포는 별도 승인 후 [Cloudflare 가이드](../../docs/deployment.md)대로 수행한다. 개인 정보, 키, 출처 원문은 공개하지 않는다.
