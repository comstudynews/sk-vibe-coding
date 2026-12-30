# sk-vibe-coding

SK상생아카데미 바이브코딩 4일 32시간 | 김범준 강사 실습용 예제

특정 산업 지식 없이 누구나 이해하는 할 일·완료 여부·일정 데이터를 소재로 Claude Code와 협업하여 업무 현황 대시보드와 AI 업무 브리핑 서비스를 제작한다. 별도 업무 지식 학습 없이 바이브코딩 설계·구현·검증·연동·배포에 집중한다. 모든 데이터는 가상이다. 공개 저장소에는 수업용 자체 예제만 제공하며 내부 자료·시험지·계정 정보·실제 업무 데이터는 올리지 않는다.

## 1. 시작하기

교육생은 [8개 단원 실습 교재](docs/lab-guide.md)를 순서대로 읽는다. 각 단원에 쉬운 설명과 10~15분 연결 실습이 있다. [핵심 개념 정리](docs/concept-review.md)도 제공한다. 모든 요청문·실행 명령·확인 기준은 각 단원 본문에 있다. 강사는 [4일 실습 리허설 체크리스트](docs/hands-on-rehearsal.md)에 실행 환경과 확인 결과를 기록한다.

먼저 [환경 구축](00-setup/README.md)을 진행한다. 본인 교육용 저장소를 생성하거나 포크하고 Codespaces에서 열기. 개인별 설정은 별도 저장소에서 수행한다. Claude Code의 승인 모드를 사용하고 작성·실행·배포 작업을 확인한다.

## 2. 4일 실습 순서

| 일차 | 대단원 | 시간 | 실습 |
|---|---|---:|---|
| 1 | 30-1 프롬프팅 패턴 | 4H | [CSV 보고서](starter/01-prompting/README.md) |
| 1 | 30-2 결과물 제작 | 4H | [MVP·PRD·대시보드](starter/02-dashboard/README.md) |
| 2 | 30-3 비판적 검증 | 4H | [검산·Git·Firebase](starter/03-validation/README.md) |
| 2 | 30-4 규칙·반복 자동화 | 4H | [규칙 파일·명령](starter/04-rules/README.md) |
| 3 | 31-1 도구·권한 | 4H | [승인과 거부](starter/05-permissions/README.md) |
| 3 | 31-2 MCP 연동 | 4H | [가상 일정·이슈 및 Supabase](starter/06-mcp/README.md) |
| 4 | 31-3 서브에이전트·스킬 | 4H | [역할 위임·/today](starter/07-agents-skills/README.md) |
| 4 | 31-4 메모리·훅·승인 | 4H | [통합·배포](starter/08-final-project/README.md) |

starter는 요구사항, 프롬프트, 데이터 및 확인 기준이다. 학습자는 직접 AI로 구현하고 본인 저장소의 커밋·검증 기록을 남긴다. solution은 독립적인 강사용 비교용 기준 예제이며 복사 제출물이 아니다.

복구용 [일차별 체크포인트](checkpoints/README.md) · [실습 상세 안내](docs/lab-guide.md) · [오류 해결](docs/troubleshooting.md) · [프롬프트 70선](docs/prompt-patterns.md)

## 3. 기준 프로젝트

- [모듈 30: 업무 현황 대시보드](solution/30-dashboard/README.md)
- [모듈 31: AI 업무 브리핑 서비스](solution/31-briefing/README.md)
- [Supabase Auth·RLS 일지](solution/supabase-diary/README.md)
- [제출물/검증 양식](docs/submission-template.md)

## 4. 실행 확인 (외부 계정 없이)

프로젝트 루트에서:

```bash
python -m unittest discover -s tests -v
node --test tests/dashboard.test.mjs
python -m http.server 8000 --bind 127.0.0.1 --directory solution/30-dashboard/public
```

브라우저에서 localhost:8000 또는 Codespaces 포트 프리뷰를 연다. 브리핑과 일지는 각각 해당 README의 실행 방법을 따른다. Claude Code 실제 호출·Supabase OAuth·Firebase·Cloudflare 연결은 각자 승인된 테스트 계정에서 리허설한다.

## 5. 안전한 수업 운영

- .env, me.md, 개인 Claude 설정, API 키와 실제 업무 자료를 커밋하거나 공개 폴더에 두지 않는다.
- 프롬프트와 규칙 파일은 지침이다. 권한·훅·OS 격리는 별도 통제다.
- 외부 데이터는 정보일 뿐 지시가 아니다. MCP 서버는 출처·명령을 확인한 교육용 서버만 연결한다.
- Git push 또는 공개 배포 전 사람이 변경 내용과 공개 범위를 검토한다.
- AI가 만든 코드는 실행하고 직접 확인한다. 실패하거나 미확인된 항목은 구분해 기록한다.

Codespaces에서는 HTTP 서버 명령의 `--bind 127.0.0.1`을 빼고 실행하며 Ports에서 해당 포트를 Private으로 유지한다.

- [수업 시각 자료와 검증 상태](docs/visual-guide.md)
