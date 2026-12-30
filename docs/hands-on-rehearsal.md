# 4일 실습 리허설 체크리스트

강사가 수업 전에 동일한 교육 환경에서 [8개 단원 실습 교재](lab-guide.md)를 직접 따라 하며 실행과 복구를 점검하는 문서다. 요청문·명령어·상세 설명은 각 단원 본문에 있다. 이 체크리스트는 별도 차시를 추가하지 않는다.

## 공통 환경 확인

- [ ] [환경 구축](../00-setup/README.md)을 실행하여 교육 계정 인증, 사용량·사용 정책, Python·Node·Git·Claude Code 버전과 개인 사본을 확인했다.
- [ ] OS와 터미널 종류, Codespaces Private 포트 또는 로컬 HTTP 연결을 확인했다.
- [ ] 숨김 .claude 폴더와 루트 .gitignore를 복사하고 가상 자료만 사용한다. 실제 회사 계정·키·자료는 포함하지 않는다.
- [ ] 외부 교육 계정 및 배포 공개 범위를 준비했다. 실제 미확보 항목은 시연 또는 미검증으로 기록한다.
- [ ] [장애 복구](troubleshooting.md), [일차별 체크포인트](../checkpoints/README.md), [검증 현황](verification-status.md)을 먼저 확인했다.

## 반일별 리허설

| 단원 | 직접 확인할 결과 | 막히면 |
|---|---|---|
| [30-1](lessons/30-1.md) | A0/A2+B 답변 분리 보존, 전체 5/3/60%, 운영 100%, 기획 0%, 품질 50% | [CSV 자료](../starter/01-prompting)로 새 세션 |
| [30-2](lessons/30-2.md) | starter 폴더 전체 복사, 계획→수동 승인, HTTP 서버 유지·재실행과 실제 화면, 품질 2/1/50%, 완료 필터 목록 1건 | [Day 1](../checkpoints/day01) 사본으로 이어서 구현 |
| [30-3](lessons/30-3.md) | 예외 입력, HTTP 200/404, Git 기준 커밋·diff·복구 후 상태, revert일 때만 새 복구 커밋, Firebase 시연 | [Day 2](../checkpoints/day02) 및 [배포 안내](deployment.md) |
| [30-4](lessons/30-4.md) | 규칙 로드 확인, 전후 보고서 비교·보존, 품질 50%/운영 100% | [규칙 템플릿](../starter/04-rules), 정확한 프로젝트 폴더·CLI 지원 확인 |
| [31-1](lessons/31-1.md) | 읽기·승인·거부·보호 경로 시험, 보호 파일 유지 | [Day 3](../checkpoints/day03) 사본, 권한만 먼저 확인 |
| [31-2](lessons/31-2.md) | /mcp, 실제 정상 2/2·다른 날짜 0/2·잘못된 날짜 오류, RLS 두 계정 | [브리핑 안내](../solution/31-briefing/README.md), [RLS 시연](../solution/supabase-diary/README.md) |
| [31-3](lessons/31-3.md) | /agents, 두 역할의 정상·오류 초안 검토, /today 날짜 누락·정상 호출, 독립 조회·초안 일치 | [Day 3](../checkpoints/day03) 및 [Day 4](../checkpoints/day04), 명시적 데모 |
| [31-4](lessons/31-4.md) | Hook 단독·실제 차단 및 기록, PASS 두 번, NO 반려·APPROVE 승인, 실패 후 기존 승인 차단, 로컬 화면 및 Cloudflare 시연 | [Day 4](../checkpoints/day04), [브리핑 안내](../solution/31-briefing/README.md), [배포 안내](deployment.md) |

자동화 시험이나 Python MCP SDK의 실행 성공은 실제 Claude Code·브라우저·외부 계정 연동 결과를 대신하지 않는다. 실습 환경과 동일한 조건에서 확인한다. 기능이 미지원이면 오류와 실제 대체 경로를 기록한다.

수강 모듈에 맞는 [모듈 30 제출 양식](submission-module30.md) 또는 [모듈 31 제출 양식](submission-module31.md)을 열어 제출 항목의 실행 증거를 점검한다. 모듈 31의 네 단원은 같은 작업 폴더에서 이어진다. 별도 시험 사본 사용 후 원래 작업 폴더로 돌아왔는지 확인한다.

## 리허설 기록표

| 단원 | 실제 실행 환경·버전 | 확인 증거 | 결과(통과/실패/시연/미검증) | 수정할 내용 |
|---|---|---|---|---|
| 30-1 | | | | |
| 30-2 | | | | |
| 30-3 | | | | |
| 30-4 | | | | |
| 31-1 | | | | |
| 31-2 | | | | |
| 31-3 | | | | |
| 31-4 | | | | |

공식 기술 참고: [Claude Code 작업 흐름](https://code.claude.com/docs/en/common-workflows), [권한](https://code.claude.com/docs/en/permissions), [MCP](https://code.claude.com/docs/en/mcp), [서브에이전트](https://code.claude.com/docs/en/sub-agents), [Skills](https://code.claude.com/docs/en/skills), [Hooks](https://code.claude.com/docs/en/hooks), [메모리](https://code.claude.com/docs/en/memory). 실제 설치 버전과 교육기관 정책을 우선한다.
