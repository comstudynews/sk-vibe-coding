# 강사 리허설 및 독립 학습 체크리스트
실습용 가상 자료만 사용한다. 실제 Claude 화면은 교육 계정·버전별로 다르며, 예시나 수동 검산을 실제 AI 실행이라고 기록하지 않는다.

## 준비 (수업 전)
- [ ] Git, Python, Claude Code 확인: git --version, python --version (없으면 Windows py --version, macOS/Linux python3 --version), claude --version.
- [ ] 실제 승인 계정으로 Claude 로그인. 인증 실패하면 기관 담당자에게 환경·정책 확인, 승인 우회 금지.
- [ ] Git 커밋에 사용자 정보가 필요하면 개인 실습 저장소에서 git config user.name "Student", git config user.email "student@example.invalid" (실습용 예시, 실명/실제 이메일 필수 아님). 실제 사용 시 본인 값으로 변경.
- [ ] 정상 데이터 5/3/60%, 품질 2/1/50%, 운영 2/2/100%; 기준 태그 확인.
- [ ] 비교 전후 동일한 수동 승인, 모델, 데이터, 기존 지침, 자동 메모리 설정. 기관 정책 허용 시 /memory에서 두 단계 모두 자동 메모리 끄기; 제한 시 설정과 영향을 기록. /memory 목록의 없는 파일 항목을 선택하면 새로 생성될 수 있으므로 열지 않는다.

## 실측 화면 수집 (예시 아닌 본인 화면)
evidence 폴더에 아래 파일명을 사용한다. 없으면 미실시와 이유를 적는다.
- 01-rules.png: CLAUDE.md 경로 및 내용
- 02-memory.png: 지원 시 /memory에서 기존·추가 지침 확인
- 03-before-output.png, 04-after-output.png: 응답과 출력 파일 유무
- 05-quality-command.png: /daily-report 품질 호출 및 허용할 경로
- 06-quality-report.png: 실제 보고서의 2/1/50%와 근거
- 07-operation-report.png: 실제 운영 2/2/100%
- 08-git-check.png: 기준 태그 비교, 등록 및 커밋
- 동일한 파일명은 기존 캡처를 덮지 않는다. 계정/비밀값은 가린다.
- output/daily-report.md가 이미 있으면 출력 사본을 먼저 보존하고 기본 파일이 없는 상태에서 다음 호출을 시작한다. 저장 시간만으로 성공 단정하지 말고 팀·수치·근거 확인.

## 장애 대안
- Python 실행 실패: Windows에서 py -m http.server 8000 --bind 127.0.0.1 --directory public 또는 macOS/Linux에서 python3 -m http.server 8000 --bind 127.0.0.1 --directory public.
- 8000 포트 사용 중: 기존 개인 서버를 Ctrl+C로 종료하거나 8001로 바꾸고 주소도 8001로 맞춘다.
- Claude 인증/명령 목록 실패: 승인된 설치와 경로 확인, /help 또는 / 메뉴, 새 세션. 불가하면 본문 직접 요청(명령 미실시) 또는 수동 검산(Claude 실행 미실시). 
- ZIP을 푼 폴더에서 python verify-reports.py (또는 py / python3). 출력 예: 품질 총 2, 완료 1, 50%; 운영 총 2, 완료 2, 100%; 전체 5/3/60%. worksheets/example-report.md는 기대값 예시일 뿐 실측 아님.
- git diff 30-4-baseline -- public PRD.md wireframe.md .gitignore에서 변화가 나오면 변경을 확인하고 보존할 내용이면 중단. 원본을 임의 복구하지 않는다.
- 참고: Claude Code 책 123~134쪽, 142~147쪽, 제공 바이브코딩03 PDF 32~47쪽, 14 PDF 5~10쪽·11~20쪽. 노션 30-4 강사 운영 메모 기준.
- 공식 문서: https://code.claude.com/docs/en/memory 및 https://code.claude.com/docs/en/skills
