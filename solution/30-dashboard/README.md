# 기준 예제: 업무 현황 대시보드

공개용 가상 데이터의 정적 웹 페이지다. 기준 코드와 자신의 AI 생성 결과를 비교한다.

```bash
python -m http.server 8000 --bind 127.0.0.1 --directory solution/30-dashboard/public
```

localhost:8000 또는 Codespaces 프리뷰. 전체 5건/3건/60%, 품질 2건/1건/50%. 완료만 보기는 목록만 변경한다.
검산: `python solution/30-dashboard/verify.py`. 오류 재현은 별도 복사본에서 진행한다.

[PRD](../../starter/02-dashboard/PRD.md) · [검증 기록](../../starter/03-validation/checklist.md) · [배포](../../docs/deployment.md)

Codespaces에서는 HTTP 서버 명령의 `--bind 127.0.0.1`을 빼고 실행하며 Ports에서 해당 포트를 Private으로 유지한다.
