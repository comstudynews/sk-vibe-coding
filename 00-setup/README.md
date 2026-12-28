# 사전 준비 — GitHub Codespaces와 Claude Code

## 1. GitHub

① 자신의 계정으로 로그인한다. 교육용 저장소를 포크하거나 사본을 만든다. 실제 사내 저장소를 사용하지 않는다.
② Code → Codespaces → Create codespace를 선택한다. 해당 조직의 사용량 정책을 확인한다.
③ 터미널에서 `git status`, `python --version`, `node --version`, `git --version`을 확인한다.

## 2. Claude Code

① [공식 설치 안내](https://code.claude.com/docs/en/setup)를 기준으로 승인된 설치 방식을 적용한다.
② npm 방식이 수업 환경에서 지원되고 허용된 경우:
```bash
npm install -g @anthropic-ai/claude-code
claude --version
claude
```
③ 본인에게 제공된 승인된 계정으로 인증한다. 계정·API 키를 공유하지 않는다. `/help`, `/permissions`와 실제 승인 모드를 확인한다.
④ 요청: "현재 폴더의 파일만 확인해 줘. 파일은 만들거나 수정하지 마." 도구 호출과 결과를 확인한다.
⑤ 연결이 실패하면 강사 시연 및 기준 예제의 로컬 실행으로 전환한다. 버전·실패 원인을 기록한다.

## 3. 로컬 대체 환경

Windows PowerShell / macOS / Linux에서 Git, Python 3.10+, Node.js와 VS Code를 준비한다. 공식 설치 안내를 따른다.
```bash
git clone https://github.com/comstudynews/sk-vibe-coding.git
cd sk-vibe-coding
python -m http.server 8000 --directory solution/30-dashboard/public
```
macOS/Linux에서 python 명령이 없다면 python3를 사용한다. Codespaces는 Ports의 전달된 주소를 연다. 포트를 공개할 필요는 없다.
서버는 Ctrl+C로 종료한다. 브라우저에서 파일을 직접 더블클릭하지 않는다.

## 4. 실습 폴더

모듈 30·31은 각각 독립 작업 폴더에서 시작한다. starter의 데이터와 문서는 본인 저장소에 복사하고 Claude를 해당 프로젝트 폴더에서 실행한다. solution은 막힌 환경의 비교 대상으로만 쓰고 완성 코드의 출처와 변경 내역을 구분한다.

## 5. 사전 점검

- [ ] 계정 및 CLI 실행
- [ ] 기본 승인 모드 확인
- [ ] Git 및 Python 실행
- [ ] 로컬 HTTP 서버와 포트 프리뷰
- [ ] 가상 자료 외 사용하지 않음
- [ ] Firebase, Supabase, Cloudflare 교육 계정은 강사가 사전 확인 (필요 시 시연)
