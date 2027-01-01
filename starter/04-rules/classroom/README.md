# 30-4 교실 실습 자료
- 개인 dashboard 정상 상태(30-3)를 사용한다. 미완성이면 ZIP의 day02-recovery를 새 폴더에 복사한다. GitHub에서는 checkpoints/day02의 PRD.md, wireframe.md, public, .gitignore만 별도 복사한다.
- dashboard 옆 records-30-4/evidence 폴더를 만들고 worksheets의 comparison.md, run-log.md를 복사한다.
- A: 서버, B: 일반 터미널 Git, C: Claude Code. 규칙 없이 첫 요청을 기록한 후 templates/CLAUDE.template.md의 내용으로 루트 CLAUDE.md를 작성한다. 새 세션에서 같은 요청을 기록한다.
- templates/daily-report.md를 .claude/commands/daily-report.md로 복사하고 품질, 운영, 빈 인수 순으로 실행한다. output/daily-report.md는 매 실행 후 다른 이름으로 복사 보존한다.
- 기록은 실제 값만 쓴다. example-report.md는 수동 검산 예시다. 원본과 승인 범위는 지킨다.
- ZIP 루트에서 python verify-reports.py 또는 GitHub 자료에서 python verify-reports.py <개인 dashboard/public/tasks.json 경로> 실행. 이는 AI 동작이 아닌 독립 기대값 계산이다.
- 제출은 worksheets/submission-module30.md 참조. output/은 Git 제외. 승인 없이 push/공개 배포 금지.
- 공식 단원: https://github.com/comstudynews/sk-vibe-coding/blob/main/docs/lessons/30-4.md
