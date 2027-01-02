# 30-4 교실 실습 자료 (최종 보완본)
1. 30-3 정상 개인 dashboard를 사용하거나 ZIP의 day02-recovery를 새 dashboard 폴더로 복사한다. GitHub에서는 checkpoints/day02의 PRD.md, wireframe.md, public 폴더와 저장소 최상위 /.gitignore를 복사한다. Day 2에 이미 있는 CLAUDE.md와 .claude/commands는 비교용 사본에 복사하지 않는다.
2. dashboard 옆 records-30-4/evidence를 만들고 worksheets의 양식을 복사한다. A 서버, B 일반 셸/Git, C Claude Code.
3. git status가 깨끗한 정상 기준에서 git tag 30-4-baseline을 실행한다. 기존 태그가 있다면 git rev-parse 30-4-baseline과 git rev-parse HEAD가 같은지 확인한다. 다르면 덮어쓰지 않고 새 독립 사본에서 실습한다.
4. 원래 output 폴더가 있으면 records-30-4/preexisting-output으로 보존(대상이 있으면 다른 이름), dashboard에 빈 output 폴더를 만든다. 규칙 적용 전후 같은 요청, 모델, 데이터, 승인(원본 읽기·개인 output 쓰기만), 가능한 한 동일한 메모리 설정을 유지한다.
5. 첫 요청 이후 응답을 before-quality.md로 보존한다. 새로 생성된 output 폴더를 records-30-4/before-output으로 이동하고 다시 빈 output 폴더를 만든다. CLAUDE.md를 템플릿 그대로 만들고 새 세션에서 같은 요청을 실행한다. 응답 after-quality.md와 실제 출력을 after-output으로 보존한다. 같은 이름이면 기존 파일을 덮지 않는다. 규칙이 없어도 좋은 결과가 나올 수 있다.
6. templates/daily-report.md를 .claude/commands/daily-report.md로 복사한다. output/daily-report.md의 이전 파일은 매 호출 전에 보존하고, 새 파일의 팀명·수치·근거를 실제 확인한다. 품질·운영·빈 인수 순으로 각각 실행한다.
7. dashboard 루트에서 git diff 30-4-baseline -- public PRD.md wireframe.md .gitignore 실행. 출력 없음 및 git status --short 확인. 변경을 찾으면 중단한다. git check-ignore output/daily-report.md로 제외 확인 후 필요한 두 파일만 등록 및 커밋한다.
8. ZIP 루트에서 python verify-reports.py (Windows: py, macOS/Linux: python3) 실행. GitHub 자료에서는 개인 tasks.json 경로를 따옴표로 감싸 인수로 전달한다. 계산 검증만 수행하며 실제 AI 동작은 시험하지 않는다.
9. worksheets/submission-module30.md에 실제 결과를 기록한다. output은 Git 제외. 승인 없이 push·배포 금지.
10. 강사 리허설 및 장애 대응은 rehearsal.md 참조. 원본 단원: https://github.com/comstudynews/sk-vibe-coding/blob/main/docs/lessons/30-4.md
