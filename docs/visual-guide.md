# 수업 시각 자료 (4차 개선)

19개 그림은 가상 업무 데이터와 실습 코드의 관계를 설명하거나 확인할 결과를 안내하는 용도이다. 실제 브라우저 캡처나 실제 Claude Code 연동이 확인되지 않은 그림은 명시한다. 독립 SDK·HTTP·Git·guard.py 시험을 UI 실행으로 해석하지 않는다.

| 단원 | 그림 | 성격 |
| --- | --- | --- |
| 30-1 | [01-workspace.png](images/01-workspace.png) | 작업 폴더·터미널·Claude 입력 위치(개념도). |
| 30-1 | [02-prompt-comparison.png](images/02-prompt-comparison.png) | 같은 자료로 요청 비교와 독립 검산. |
| 30-2 | [dashboard-poc-prototype-mvp.png](images/dashboard-poc-prototype-mvp.png) | PoC·프로토타입·MVP 비교(개념도). |
| 30-2 | [dashboard-wireframe.png](images/dashboard-wireframe.png) | 필수와 추가 기능을 구분한 와이어프레임. |
| 30-2 | [dashboard-filter.png](images/dashboard-filter.png) | 품질팀 완료 필터 예상 화면(실제 브라우저 캡처 아님). |
| 30-2 | [dashboard-all.png](images/dashboard-all.png) | 완성 기준 전체 예상 화면(실제 브라우저 캡처 아님). |
| 30-3 | [07-http-status.png](images/07-http-status.png) | HTTP 200·404 직접 요청 결과 및 개발자 도구 확인 안내. |
| 30-3 | [08-git-diff.png](images/08-git-diff.png) | 별도 사본에서 직접 시험한 Git diff와 restore. |
| 30-4 | [09-project-tree.png](images/09-project-tree.png) | 프로젝트 루트와 기존·생성 파일 배치. |
| 30-4 | [10-repeat-report.png](images/10-repeat-report.png) | 반복 명령과 첫 출력 보존(기대 결과). |
| 31-1 | [11-permission-check.png](images/11-permission-check.png) | Day 3 권한 규칙 기대 결과(실제 CLI 미확인). |
| 31-2 | [12-mcp-architecture.png](images/12-mcp-architecture.png) | MCP Host·Client·Server 구조. |
| 31-2 | [13-mcp-test.png](images/13-mcp-test.png) | 등록과 연결, 호출 구분 및 SDK 조회 기준. |
| 31-2 | [19-rls-accounts.png](images/19-rls-accounts.png) | 사용자 A/B 접근 정책 기대 결과(실계정 미검증). |
| 31-3 | [14-review-agents.png](images/14-review-agents.png) | 정상·오류 가상 초안 및 두 역할의 검토 기준. |
| 31-3 | [15-skill-flow.png](images/15-skill-flow.png) | Skill과 독립 검산·승인 대기(개념도). |
| 31-4 | [16-hook-flow.png](images/16-hook-flow.png) | Hook 단독 스크립트 시험 및 실제 CLI 기대 결과. |
| 31-4 | [17-approval-flow.png](images/17-approval-flow.png) | 검토와 승인, 별도 배포의 관계. |
| 31-4 | [18-briefing-demo.png](images/18-briefing-demo.png) | 가상 브리핑 JSON 예상 결과(실제 조회·승인 및 화면 캡처 아님). |

## 검증 상태

기준 코드: `10e4828749997141490725a1de52133dedcf4dda`. 4차 작업 사본에서 Python 19개 및 JavaScript 6개 시험 통과. 교육용 HTTP 서버 200/404와 임시 Git 사본 복구·원본 바이트 일치, guard.py 종료 코드 2/0을 직접 재확인했다. 실제 브라우저 캡처 3개, Claude Code 연동, Supabase 실계정 및 배포는 강의 전 리허설에서 따로 확인한다. 그림은 10개 수정, 6개 유지, 3개 예상 화면 유지. 외부 도서 사진이나 내부 평가 자료는 공개하지 않는다.
