# Supabase Auth·RLS 개인 업무 일지

교육용 계정 두 개로 같은 데이터베이스에서 행 접근 정책을 직접 검증한다. 실제 사용자의 기록은 사용하지 않는다.

1. 새 개인 교육용 Supabase 프로젝트를 생성하고 [schema.sql](schema.sql)을 SQL Editor에서 실행한다. 기존 테이블이 있으면 중단한다.
2. Authentication에서 별도 교육용 계정 A·B를 준비한다.
3. public/config.local.example.js를 config.local.js로 복사하고 프로젝트 URL 및 publishable/anon 공개 키만 넣는다. secret/service_role 키는 절대 넣지 않는다. 공개 키라도 교육 프로젝트만 사용하고 RLS를 켠다. config.local.js는 Git 제외 대상이다.
4. 저장소 루트에서 `python -m http.server 8002 --bind 127.0.0.1 --directory solution/supabase-diary/public` 실행. localhost:8002에서 A가 가상 기록을 추가하고 로그아웃한다. B로 로그인해 A 기록이 표시되지 않는지 확인한다.
5. 승인된 테스트 사용자 세션에서 다른 user_id로 insert를 시도했을 때 거부되는지, 본인 행 update 허용과 delete 정책 부재를 별도로 시험한다. SQL Editor의 관리자 세션은 사용자 접근 시험이 아니다. 오류 또는 영향 행 0건 등 응답이 달라질 수 있으므로 재조회한다. 실제 계정 없이는 미검증 상태다.
6. 원격 MCP는 개발 도우미의 별도 연결이다. 승인된 교육 프로젝트의 project_ref, read_only=true를 확인하고 공식 설치 안내로 연결한다. 실제 앱은 Supabase JS를 사용한다.
[공식 RLS](https://supabase.com/docs/guides/database/postgres/row-level-security) · [MCP 안내](https://supabase.com/docs/guides/ai-tools/mcp)

이 샘플의 JS는 CDN에서 Supabase v2 모듈을 불러온다. 외부 접속 및 테스트 계정이 필요하다. 인증키를 공개 저장소·채팅에 올리지 않는다. 기본 대시보드/브리핑은 외부 라이브러리 없이 실행한다.

수정·삭제 시연: A가 등록한 가상 기록 ID를 적고 A의 수정 시험 버튼으로 문장을 변경한다. 삭제 차단 시험은 오류 또는 영향 행 0건이며 다시 조회해 행이 남는지 확인한다. B로 로그인하고 A의 ID를 넣어 수정·삭제를 시도한다. A 계정으로 돌아와 기존 문장이 그대로인지 확인한다. 실제 사용자 계정 두 개를 사용한 검증은 아직 수행하지 않았다.

Codespaces에서는 HTTP 서버 명령의 `--bind 127.0.0.1`을 빼고 실행하며 Ports에서 해당 포트를 Private으로 유지한다.
