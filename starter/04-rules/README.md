# 30-4 규칙 파일과 반복 자동화

① 규칙이 없는 새 세션에서 팀별 보고서를 요청한다. 결과 형식·원본 수정 여부 등을 기록한다.
② [CLAUDE.template.md](CLAUDE.template.md)를 자기 작업 프로젝트의 CLAUDE.md로 복사한 뒤 동일 요청을 수행한다. 실제 규칙 로드와 결과 차이를 확인한다.
③ [daily-report.md](daily-report.md)를 프로젝트의 .claude/commands/daily-report.md로 복사하거나, 동일 목적의 Skill로 재구성하여 /daily-report 품질을 실행한다. 명령이 인식되는지 확인한다.
④ 규칙 파일은 강제 권한이 아니다. 민감한 변경은 다음 모듈의 권한 설정으로 통제한다.
⑤ 검증 로그와 직접 수정한 내용을 회고한다.

추가 개념·실습 절차·통과 기준: [8개 단계 상세 안내](../../docs/lab-guide.md), [장애 복구](../../docs/troubleshooting.md), [일차별 체크포인트](../../checkpoints/README.md).
