# 30-3 제출물 작성 예시
이 문서는 형식 설명용 예시다. 실제 학생이 실행한 증거나 실제 커밋 ID가 아니다. 아래의 값과 파일 이름을 본인 결과로 교체한다.
- 학습자: (본인 이름)
- 작업 폴더: study-30/dashboard
- 정상 기준 커밋: (git log -1 --oneline의 실제 ID)
- 브랜치: verify-dashboard
| 항목 | 기대값 | 실제값 예시 | 판정 예시 | 증거 예시 |
|---|---|---|---|---|
| 전체 | 5/3/2/60%, 목록 5 | 5/3/2/60%, 목록 5 | 통과 | 01-normal.png |
| 운영 | 2/2/0/100% | 2/2/0/100% | 통과 | 기록 또는 캡처 |
| 기획 | 1/0/1/0% | 1/0/1/0% | 통과 | 기록 또는 캡처 |
| 품질 | 2/1/1/50%, 목록 2 | 2/1/1/50%, 목록 2 | 통과 | 기록 또는 캡처 |
| 품질 완료만 보기 | 50%, ID 5 | 50%, ID 5 | 통과 | 02-filter.png |
| 빈 배열 | 0/0/0/0%, 목록 0 | 0/0/0/0%, 목록 0 | 통과 | 03-empty.png |
| 중복 ID | 오류 안내 | 중복 ID: 1 | 통과 | 04-duplicate.png |
| 미지정 상태 | 오류 안내 | 지원하지 않는 상태: unknown | 통과 | 05-unknown.png |
| 404 | 오류 안내 | HTTP 404 | 통과 | 06-http404.png |
| 필터 오류 | 고의 100% | 100%, ID 5 | 통과(재현) | 08-filter-before.png |
| 필터 수정 | 50%, ID 5 | 50%, ID 5 | 통과 | 09-filter-fixed.png |
| 최종 복구 | 60%, 품질 50% | 60%, 품질 50% | 통과 | 10-final-restored.png |
| 배포 | 공개 주소 검증 | 미실시 | 미실시 | 없음 |
복구 예시: public/tasks.json 미스테이징 변경 확인 → git restore public/tasks.json → git status --short 출력 없음 → 전체 60%, 품질 50% 확인.
AI 근거 기록 예시: 오류는 summarize(shown)이라서 품질 완료 목록 한 건으로 계산. 수정안은 summarize(data,$('team').value). PRD·데이터 변경 제안은 거절. 실제 AI 응답과 승인 기록을 별도로 붙인다.
코드 증거: evidence/filter-before.mjs, filter-after.mjs, filter-before-diff.txt, filter-after-diff.txt.
실제 미실시 항목은 예시값을 복사하지 말고 미실시로 남긴다.
