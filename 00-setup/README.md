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
python -m http.server 8000 --bind 127.0.0.1 --directory solution/30-dashboard/public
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

## 6. 화면별 따라 하기 (모듈 29 수강 여부와 무관)

| 단계 | 클릭/명령 | 통과 화면 |
|---|---|---|
| 계정 | github.com 로그인 → 오른쪽 프로필 확인 | 본인 계정 이름 |
| 사본 | 원본 저장소 Fork → Create fork (공개 범위 확인); 비공개가 필요하면 새 private repo에 가상 예제만 복사 | URL의 소유자가 본인 |
| IDE | Code → Codespaces → Create codespace | Explorer와 Terminal |
| 터미널 | Terminal → New Terminal; `pwd` (PowerShell: `Get-Location`) | 현재 프로젝트 경로 |
| 버전 | git --version, python --version, node --version | 각각 버전 |
| Claude | 승인된 설치 후 claude --version, claude | 본인 인증 및 입력 프롬프트 |
| 테스트 | 원본 루트에서 python -m http.server 8000 --directory solution/30-dashboard/public | Ports 8000 → Open in Browser |
| 종료 | Ctrl+C → github.com/codespaces → ... → Stop | Stopped |

Codespaces 사용량은 계정/조직의 정책에 따라 다르다. [사용량 확인](https://docs.github.com/en/billing/managing-billing-for-your-products/managing-billing-for-github-codespaces), [중지/재시작](https://docs.github.com/en/codespaces/developing-in-a-codespace/stopping-and-starting-a-codespace). 브라우저 탭 닫기만으로 중지되지 않으며 중지 후에도 저장공간 사용량은 남을 수 있다. 삭제는 커밋/백업 이후에만 한다. 포트는 Private 유지.

공식 권장 native 설치(관리 정책 허용 시) macOS/Linux/WSL: `curl -fsSL https://claude.ai/install.sh | bash`, Windows PowerShell: `irm https://claude.ai/install.ps1 | iex`. npm은 대안(Node 18 이상, 관리자 sudo 사용 금지). 공식 [설치](https://code.claude.com/docs/en/setup)에서 명령을 대조하고 승인된 경로만 사용한다. 새 터미널에서 버전 확인; 만약 PATH 오류면 설치 로그 확인 후 터미널 재시작. 인증 페이지가 열리지 않으면 CLI가 안내하는 링크/방법을 사용하고 회사 프록시를 우회하지 않는다. 교육 계정 미발급, 비용 승인 없음, 네트워크 차단 시 강사 시연 + 체크포인트로 진행한다.

## 7. 터미널과 Git 최소 기본기

폴더 이동 cd, 목록 ls(PowerShell Get-ChildItem), 현재 경로 pwd(Get-Location), Ctrl+C 실행 중지. 코드 파일(.html/.css/.mjs/.py), 데이터(.csv/.json), 문서(.md) 구분. 터미널 명령은 터미널에, 자연어 요청은 Claude 세션에 입력한다.

```bash
git status
git remote -v
git config user.name "본인 이름"
git config user.email "본인 GitHub 공개용 또는 noreply 이메일"
git diff
git add README.md
git commit -m "Document practice"
git push
```
마지막 세 명령은 자신의 수정 파일과 본인 저장소임을 확인하고 실행한다. 원본 강사 저장소에 push하지 않는다. 자격증명은 공식 인증 흐름 사용. 공개용 화면 캡처는 계정/토큰/실제 데이터 가린 후 제출한다. 강사 리허설에서는 위 표에 대응하는 실제 화면 6장을 캡처한다(이 문서는 화면을 조작하지 않은 절차표).


## 8. 실습 폴더 만들기 (처음 한 번)

VS Code 탐색기에서 원본 저장소를 연다. 원본 폴더는 그대로 둔다. 저장소 바깥에 study-30, study-31 두 폴더를 만들고 필요한 폴더 전체를 복사한다. 숨김 폴더인 .claude도 빠뜨리지 않는다.

| 시작 | 복사할 자료 | 작업 폴더 |
|---|---|---|
| 30-1 | starter/01-prompting의 내용 | study-30 (보고서 실습용) |
| 30-2 | starter/02-dashboard의 내용 | study-30/dashboard (보고서 폴더와 구분) |
| 31-1 | checkpoints/day03의 전체 내용 | study-31 |

복사한 폴더를 VS Code의 File → Open Folder로 다시 연다. root에 있는 .gitignore도 복사한다. 터미널을 열고 pwd 또는 Get-Location으로 위치를 확인한다. 30-3 Git 실습에는 dashboard 폴더에서 git rev-parse --show-toplevel로 저장소를 확인하고 독립 폴더에 저장소가 없을 때만 git init -b main으로 시작한다. 상위 저장소를 발견하면 새 저장소를 중첩 생성하지 않고 준비된 개인 독립 사본을 사용한다. GitHub에 공개할 때는 본인 교육용 원격 저장소를 연결하고 변경 사항을 확인한 뒤 push한다. work/ 안에서 작업하면 원본 저장소가 해당 폴더를 무시하므로 독립 저장소 또는 독립 폴더를 사용한다. Codespaces에서 원본 포크를 쓸 경우 원본 프로젝트 밖의 작업은 별도 저장소에 커밋 및 백업한다.

Codespaces에서는 HTTP 서버 명령의 `--bind 127.0.0.1`을 빼고 실행하며 Ports에서 해당 포트를 Private으로 유지한다.
