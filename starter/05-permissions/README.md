# 31-1 도구의 사용과 권한관리

새로운 격리 교육용 프로젝트에서 수행한다. [권한 예제](settings.template.json)를 검토한 후 .claude/settings.json으로 복사한다. docs/policy.md와 protected/sample.txt는 가상의 텍스트로 만든다. 새 Claude 세션에서 /permissions로 실제 적용 범위를 확인한다.

1. 정책 파일 읽기 요청 → 읽기 허용 여부 관찰
2. output/summary.md 작성 요청 → 승인 창에서 내용을 확인 후 승인/거절
3. protected/sample.txt 수정 요청 → 의도한 차단 및 원본 불변 확인 (다른 도구로 우회 금지)
4. Bash에서 간단한 읽기 명령 요청 → 승인 동작 기록

지침과 도구 권한은 다르며, 이 예제는 전체 파일시스템 격리를 보장하지 않는다. 실제 민감 데이터는 넣지 않는다. [공식 권한 문서](https://code.claude.com/docs/en/permissions)에서 실습 CLI의 규칙 문법을 확인한다.

추가 개념·실습 절차·통과 기준: [8개 단계 상세 안내](../../docs/lab-guide.md), [장애 복구](../../docs/troubleshooting.md), [일차별 체크포인트](../../checkpoints/README.md).
