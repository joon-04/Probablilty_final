존버 계산기 (1조 최종 연구 결과를 옮긴 웹 계산기)

jonber_calculator.html 하나만 브라우저로 열면 동작합니다 (데이터가 파일 안에 들어 있음).
                 온라인 버전: https://claude.ai/artifact/2Msc85mfFUmQReZkZAc5R4

데이터를 다시 만들 때 (분석 코드 폴더 code/ 안에서 실행, common.py·data 필요)
  python calc_data.py   679개 시작일 × 보유기간 5개의 일시·분할 수익률, 예금·물가 수익률,
                        블록 부트스트랩 95% 범위, 정규 근사 값 → data.json
  python calc_dd.py     각 사람이 보유 중 가장 나빴던 때(최저 평가액과 날짜) → dd.json
  두 json을 html 안의 const J=..., const DD=... 자리에 넣으면 됩니다.
