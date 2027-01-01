# 30-3 강사 사전 리허설
4H 진도: 1~42쪽 60분 / 43~68쪽 90분 / 69~96쪽 90분. 설치/인증은 사전 준비, 실제 휴식은 운영표 준수.
## 로컬
- 승인된 교육 환경에서 Git, Python, Claude Code, 브라우저 준비. A 서버 / B Git / C Claude.
- 별도 기준본으로 정상 기준 커밋 후 빈 배열, 중복 ID, unknown, 404, 필터 오류를 순서대로 시험. 각각 정상 복귀 확인.
- 필터 변경 전 Ctrl+S, Ctrl+R. 오류 코드와 diff를 증거 폴더에 저장. AI 수정 후 새로고침과 diff --no-index 비교.
- 교육 계정에서 Claude 인증·승인 모드·읽기 전용 요청을 사전 확인. 실제 계정이나 비용 정책 우회 금지.
## Firebase Hosting (승인된 교육용 프로젝트·별도 저장소에서만)
1. 승인 계정·권한, Node/npm 및 Firebase CLI를 확인한다. 기관이 허용하면 npm install -g firebase-tools. firebase --version, firebase login을 실행.
2. 별도 교육용 dashboard 폴더에서 firebase init hosting. 올바른 프로젝트 선택, public 지정, 기존 index.html 덮어쓰기 No. 생성된 firebase.json과 .firebaserc의 프로젝트 및 공개 폴더를 확인한다.
3. Firebase 초기 GitHub 연동은 관리자 승인 아래 공식 안내 https://firebase.google.com/docs/hosting/github-integration 을 따라 사전 구성한다. PR preview 및 main live 배포가 실제로 동작할 경우만 시연한다. 계정 비밀값을 화면/저장소에 노출하지 않는다.
4. 승인된 교육용 프로젝트에 정상 버전 A를 운영 배포해 URL과 릴리스 이력을 남긴다. firebase deploy --only hosting은 교육 프로젝트가 정확한 것을 확인한 강사만 실행한다.
5. 독립 교육 저장소 작업 브랜치에서 화면의 교육용 제목만 바꾼 B를 준비한다. public 가상 데이터와 5/3/60%, 품질 2/1/50%, 목록 ID 5 기준 유지. firebase hosting:channel:deploy review로 Preview를 열어 확인한다. 연동 준비된 경우 PR을 열어 검토 및 승인 후 main으로 병합해 B 운영 릴리스를 확인한다. 연동 미준비라면 PR 흐름은 설명하고 직접 운영 반영은 승인된 강사 환경에서만 진행한다.
6. Firebase Console Hosting 릴리스 이력에서 이전 정상 A를 식별해 지원되는 롤백 기능으로 복귀한다. 운영 URL에서 A 제목과 수치 재검증. Git 이력도 별도 확인. 시연 뒤 교육 프로젝트 상태와 공개 범위 점검.
7. 시간, 대상 프로젝트(비밀값 제외), preview/운영 URL, A/B 릴리스 식별 정보, 결과와 화면을 기록. 인증·권한·배포 제한으로 금지된 경우 미실시를 기록하고 로컬 실습 계속. 실제 운영 서비스 연결 및 비용 정책 우회 금지.
