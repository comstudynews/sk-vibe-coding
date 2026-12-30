# 검토 연습용 가상 초안
두 파일 모두 data/demo-source.json 기준의 교육용 가상 자료다. 실제 MCP 조회 기록이나 AI 작성 결과가 아니다.
- briefing-draft-normal.md: 날짜, 건수, 목록, 근거, 검토 제목을 정확하게 표시한 초안.
- briefing-draft-wrong.md: 일정 999건, 미완료 이슈 목록에 원본에 없는 T999 추가(목록 건수는 3건), 필수 근거 제목 누락.

반드시 별도 시험 사본에서 두 파일과 data/demo-source.json을 읽기 전용 검토한다. 실제 작업의 output에 복사하지 않는다.
오프라인 승인 실습은 프로젝트 루트에서 python scripts/make_demo_draft.py로 정상 초안을 생성한 다음 README의 --demo 절차를 따른다.
