# Firebase Hosting 예행연습 및 Cloudflare Pages 배포

실습 계정과 가상 데이터만 사용한다. 실제 서비스는 연결하지 않는다. 아래 연결 화면이나 CLI는 수업 환경에서 사전 검증할 것.

## 1. Firebase Hosting (모듈 30)

자신의 대시보드 폴더에서 실행한다. 강사의 기준 프로젝트를 쓸 경우 solution/30-dashboard로 이동한다.

```bash
npm install -g firebase-tools
firebase login
firebase init hosting
firebase hosting:channel:deploy review
```

교육용 프로젝트 선택, 공개 폴더 public, 기존 index.html 덮어쓰기 No. 표시된 Preview URL을 열어 인수 기준을 직접 확인한다. 초기 GitHub 연동은 관리자 권한을 가진 강사가 사전 구성한다. PR preview와 main live 자동 배포를 켠 경우에만 두 경로가 작동한다. Firebase 콘솔의 Hosting 릴리스에서 이전 정상 배포로 복구하고 저장소 변경도 별도 검토한다. [공식 연동](https://firebase.google.com/docs/hosting/github-integration).

## 2. Cloudflare Pages (모듈 31)

① 개인 실습 저장소에 프로젝트를 커밋. 비밀 정보 없는 public/만 배포 대상으로 확인한다.
② Workers & Pages에서 Pages Git integration을 선택하고 교육용 GitHub 저장소만 연결한다.
③ 기준 프로젝트를 그대로 실험하는 경우 프레임워크 preset 없음, build command 없음, build output directory `solution/31-briefing/public`로 지정한다(수강생 독립 저장소는 `public`). 루트 설정에 따라 경로를 맞춘다.
④ 작업 브랜치 변경을 push하기 전 공개 범위와 내용을 사람이 검토한다. Preview URL과 운영 배포 주소 모두에서 정상·오류·빈 결과를 확인한다.
⑤ 성공/실패, 공개 URL, 검증과 승인 기록을 제출한다. 연결이 불가능하면 시연/로컬 검증으로 대체하고 배포 미확인으로 기록한다.

[Cloudflare Git integration](https://developers.cloudflare.com/pages/get-started/git-integration/)
