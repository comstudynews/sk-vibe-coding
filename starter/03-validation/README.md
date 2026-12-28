# 30-3 결과 검증·Git·Firebase

① 이전 단계의 페이지와 PRD를 대조한다. 수치·UI·예외 입력을 각각 확인한다.
② [검증 기준](checklist.md)을 활용한다. [기준 검산 코드](../../solution/30-dashboard/verify.py)를 비교하여 자신이 검산 스크립트를 작성한다.
③ 파일 경로를 잘못 지정한 별도 사본으로 실패를 재현하고 최소 범위 수정 요청을 한다.
④ 성공 상태에서 git status, git diff 후 커밋. 작은 변경은 기능 브랜치에서 진행하고, 이전 공유 커밋의 취소는 git revert를 검토한다. 미커밋 변경을 버리기 전 별도 복사한다.
⑤ [배포 가이드](../../docs/deployment.md)에 따라 사전 준비된 교육용 Firebase 프로젝트의 preview URL을 확인한다. 오류가 있으면 미확인으로 남긴다.

추가 개념·실습 절차·통과 기준: [8개 단계 상세 안내](../../docs/lab-guide.md), [장애 복구](../../docs/troubleshooting.md), [일차별 체크포인트](../../checkpoints/README.md).
