# 30-2 첫 결과물 만들기

목표: 누구나 이해하는 가상의 일반 업무 현황을 정적 웹 화면으로 확인한다.

① 이 폴더의 [PRD.md](PRD.md), [tasks.json](public/tasks.json), [화면 설계](wireframe.md)를 자신의 작업 폴더에 복사한다.
② Plan Mode에서 [prompts.md](prompts.md)의 계획 요청을 실행한다. 기능과 제외 범위를 합의한다.
③ 기본 화면과 집계를 먼저 만들고 승인 뒤 필터, 완료만 보기, 오류 표시를 한 단계씩 추가한다.
④ `python -m http.server 8000 --directory public` 실행. localhost:8000 또는 Codespaces 프리뷰에서 확인한다.
⑤ 전체 5건/완료 3건/60%, 품질팀 2건/1건/50%를 검증한다. 빈 배열은 0건/0%, 잘못된 URL은 오류를 표시한다.

구현 대상은 index.html, app.js, style.css다. 직접 AI로 생성한다. 실패 시 [기준 예제](../../solution/30-dashboard/README.md)를 비교한다.

추가 개념·실습 절차·통과 기준: [8개 단계 상세 안내](../../docs/lab-guide.md), [장애 복구](../../docs/troubleshooting.md), [일차별 체크포인트](../../checkpoints/README.md).
