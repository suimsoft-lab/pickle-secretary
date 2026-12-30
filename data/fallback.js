/* 자동 생성 파일 — 직접 고치지 마세요.
   원본: data/dashboard.json
   갱신: python3 tools/sync_fallback.py */
window.DASHBOARD_DATA = {
  "meta": {
    "title": "성학 님의 AI 비서실",
    "assistant": "피클",
    "owner": "성학 님",
    "ownerShort": "성학 님",
    "location": "서울 강동구",
    "timezone": "Asia/Seoul",
    "updatedAt": "2026-12-31T08:00:00+09:00",
    "updatedDateLabel": "2026년 12월 31일 (목)",
    "updatedTimeLabel": "08:00",
    "sourceNote": "2026-12-31 07:34~07:45 직접 점검 — 티스토리 85건(오늘 정기 발행은 발행 단계 캡차로 8일 연속 미발행) · 운영 사이트 5곳(사주 오늘 자 기묘일 06:17 반영 · 픽마인드 2027 신년 테스트 02:15 배포 · 타로 PR #20까지 병합) · Search Console·AdSense·GA4 조회 · 어린이집 9곳(12-30 수치 630명, 폐지 2곳 제외) · 흐림·오후 눈 -9~3℃ · 국립현대미술관 서울(실내)"
  },
  "kpis": [
    {
      "id": "blog",
      "icon": "🪙",
      "label": "블로그 누적",
      "value": "85",
      "unit": "건",
      "sub": "색인 114건 · 노출 425회 · 방문 662명(12-31 확인)",
      "tone": "cyan",
      "tab": "blog"
    },
    {
      "id": "sites",
      "icon": "🌐",
      "label": "운영 사이트",
      "value": "5",
      "unit": "곳",
      "sub": "5곳 모두 200 정상 · 사주 오늘 자 기묘일 반영(06:17) · 타로 GA4 7일 활성 0명(6일째)",
      "tone": "blue",
      "tab": "blog"
    },
    {
      "id": "daycare",
      "icon": "🏫",
      "label": "어린이집 추적",
      "value": "9",
      "unit": "곳",
      "sub": "명일로 7곳 · 진황도로 2곳 · 대기 630명(폐지 2곳 제외)",
      "tone": "violet",
      "tab": "daycare"
    },
    {
      "id": "naver",
      "icon": "🛍️",
      "label": "네이버페이 포인트",
      "value": "100",
      "unit": "원",
      "sub": "12-03 확인 기준 · 조회 28일 차단",
      "tone": "amber",
      "tab": "naver"
    },
    {
      "id": "schedule",
      "icon": "📌",
      "label": "오늘 스케줄",
      "value": "7",
      "unit": "건",
      "sub": "06:28 브리핑 · 07:27 티스토리 발행 캡차(8일 연속) · 22:30 손목닥터",
      "tone": "red",
      "tab": "tasks"
    }
  ],
  "blog": {
    "site": {
      "name": "EZInvestDaily",
      "domain": "tokenpilot.tistory.com",
      "url": "https://tokenpilot.tistory.com/",
      "mode": "자동 공개 발행 · 매일 07:00",
      "category": "가상자산 정책·세금 / 코인 뉴스 / 미국 주식"
    },
    "totalPosts": 85,
    "latest": {
      "date": "2026-12-30T10:03:26+09:00",
      "dateLabel": "2026.12.30 10:03",
      "title": "비트코인 4만8천달러대로 후퇴…10년물 5.06%·7년물 입찰 5년 만에 최저 수요, 31일 FOMC 의사록",
      "url": "https://tokenpilot.tistory.com/88",
      "category": "코인 뉴스",
      "series": "정기 실행(보존 원고)",
      "verified": "RSS 제목·발행 시각(10:03:26)·sitemap(/88) 확인"
    },
    "stats": [
      {
        "label": "누적 발행",
        "value": "85",
        "unit": "건",
        "hint": "2026-12-31 07:43 기준 · 12-30 10:03 정기 보존 원고(/88)·08:15 별도 경로(/87) 포함 · 12-31 정기 실행은 발행 단계 캡차로 미발행(8일 연속)",
        "trend": "up"
      },
      {
        "label": "색인된 페이지",
        "value": "114",
        "unit": "건",
        "hint": "미색인 18건 · 12-28 갱신 보고서(12-31 확인)",
        "trend": "up"
      },
      {
        "label": "검색 노출",
        "value": "425",
        "unit": "회",
        "hint": "최근 3개월(11/16~12/28) · 클릭 5 · CTR 1.2%",
        "trend": "up"
      },
      {
        "label": "평균 순위",
        "value": "12.5",
        "unit": "위",
        "hint": "최근 3개월 (12-30 12.5 → 12.5 유지)",
        "trend": "flat"
      },
      {
        "label": "GA4 활성 사용자",
        "value": "662",
        "unit": "명",
        "hint": "최근 28일(12/3~12/30) · 07:38 조회(7일 241명·조회 251회)",
        "trend": "up"
      }
    ],
    "indexing": {
      "indexed": 114,
      "notIndexed": 18,
      "reportUpdated": "2026-12-28",
      "previous": {
        "indexed": 111,
        "notIndexed": 18,
        "label": "12-25 보고서"
      },
      "reasons": [
        {
          "label": "발견됨 - 색인 안 됨",
          "count": 7
        },
        {
          "label": "대체 페이지(정규 태그)",
          "count": 6
        },
        {
          "label": "robots.txt 차단",
          "count": 4
        },
        {
          "label": "기타 4xx",
          "count": 1
        },
        {
          "label": "크롤링됨 - 색인 안 됨",
          "count": 0
        }
      ],
      "note": "12-28 갱신 보고서 기준 색인 114건(12-25 보고 111 → +3)·미색인 18건입니다(12-31 07:44 확인). 미색인 사유는 발견됨-색인 안 됨 7·대체 페이지(정규 태그) 6·robots.txt 차단 4·기타 4xx 1·크롤링됨-색인 안 됨 0입니다."
    },
    "searchConsole": {
      "period": "최근 3개월 (2026-11-16 ~ 12-28 데이터)",
      "clicks": 5,
      "impressions": 425,
      "ctr": "1.2%",
      "avgPosition": 12.5,
      "topQueries": [
        {
          "query": "델 실적발표 시간",
          "clicks": 1,
          "impressions": 4
        },
        {
          "query": "델 실적발표일",
          "clicks": 0,
          "impressions": 24
        },
        {
          "query": "업비트 상장빔",
          "clicks": 0,
          "impressions": 10
        },
        {
          "query": "델 실적 발표 시간",
          "clicks": 0,
          "impressions": 6
        },
        {
          "query": "마이크론 실적 발표 시간",
          "clicks": 0,
          "impressions": 6
        },
        {
          "query": "dell 실적 발표 시간",
          "clicks": 0,
          "impressions": 5
        },
        {
          "query": "브로드컴 실적발표 시간",
          "clicks": 0,
          "impressions": 4
        },
        {
          "query": "오라클 실발 날짜",
          "clicks": 0,
          "impressions": 3
        },
        {
          "query": "브로드컴 실적 발표 시간",
          "clicks": 0,
          "impressions": 3
        },
        {
          "query": "dell 실적발표일",
          "clicks": 0,
          "impressions": 3
        }
      ],
      "note": "12-31 07:44 조회: 최근 3개월(11/16~12/28) 노출 425·클릭 5·CTR 1.2%·평균 12.5위 — 12-30(423·5·1.2%·12.5)보다 노출 +2, 클릭·CTR·평균 순위는 변동 없습니다. 데이터 구간이 12/28까지로 하루 늘었습니다. 상위 검색어는 델 실적발표 시간(클릭 1·노출 4)·델 실적발표일(노출 24)·업비트 상장빔(노출 10) 순입니다. 사이트맵 /sitemap.xml은 성공·발견 97(마지막 읽기 12-31 — 12-30 95에서 +2, /87·/88 반영), /rss는 성공·발견 11(마지막 읽기 12-30)입니다."
    },
    "ga4": {
      "property": "EZInvestDaily · 12-31 조회",
      "last28": {
        "activeUsers": 662,
        "views": 779,
        "sessions": null,
        "organic": null,
        "direct": null
      },
      "last7": {
        "activeUsers": 241,
        "views": 251,
        "sessions": null,
        "organic": null,
        "direct": null
      },
      "note": "12-31 07:35~07:38 GA4 정상 로딩. 최근 28일(12/3~12/30) 활성 662명·이벤트 2.9K·조회수 779·핵심 이벤트 0·최근 30분 활성 0 (12-30 보고 12/2~12/29 642·769 → 활성 +20·조회 +10, 12-31 07:13 점검값 662·779와 일치). 최근 7일(12/24~12/30) 활성 241명(-6.2%)·이벤트 973(-8.3%)·조회수 251(-9.7%)·최근 30분 활성 0. 7일 세션 채널 Direct 222·Organic Search 24·Organic Social 1·Referral 0. 7일 국가 미국 50·한국 38·영국 29·독일 28·네덜란드 17·루마니아 17·폴란드 13. 7일 조회 상위: EZInvestDaily 15·편집 원칙 6·블로그 소개 4·트럼프 반도체 수출통제법 7·2027년 FOMC 일정 5. GA4–Search Console 속성 연결은 계속 미연결입니다.",
      "stale": false,
      "checkedAt": "2026-12-31 07:38",
      "status": "정상",
      "propertyName": "EZInvestDaily"
    },
    "adsense": {
      "site": "tokenpilot.tistory.com",
      "status": "Needs attention · Low value content",
      "result": "12-22 17:59 KST 재심사 다시 미승인 — 추가 보강·재신청 여부 성학 님 결정 대기",
      "days": 18,
      "since": "2026-12-13",
      "adsTxt": "Not applicable",
      "updated": "2026-12-22 17:59",
      "note": "12-13 09:28 성학 님 지시로 고정 페이지·공지를 보강하고 재심사를 요청해 'Getting ready'로 돌아갔으나, 12-22 17:59 KST에 'Needs attention · Low value content'로 다시 미승인 판정됐습니다(요청 후 18일 경과, 이전 신청은 25일 소요). 12-31 07:43 재확인에서도 상태·Ads.txt(Not applicable)·마지막 업데이트(12-22 17:59)가 그대로입니다. 추가 보강 후 재신청할지는 성학 님 결정이 필요합니다. 같은 계정 사이트 6곳은 상태 변동이 없습니다.",
      "others": [
        {
          "site": "pickmind.kr",
          "status": "Needs attention · Low value content",
          "adsTxt": "Not found",
          "change": "11-24 이후 동일"
        },
        {
          "site": "onulmaumtarot.kr",
          "status": "Needs attention · Low value content",
          "adsTxt": "Not found",
          "change": "11-15 이후 동일"
        },
        {
          "site": "sajulens.kr",
          "status": "Needs attention · Low value content",
          "adsTxt": "Not found",
          "change": "11-04 이후 동일"
        },
        {
          "site": "babyready.kr",
          "status": "Needs attention · Low value content",
          "adsTxt": "Not found",
          "change": "12-03 이후 동일"
        },
        {
          "site": "naejipmaryeon.tistory.com",
          "status": "Getting ready",
          "adsTxt": "Not applicable",
          "change": "12-02 이후 동일"
        }
      ]
    },
    "recentPosts": [
      {
        "date": "2026.12.30",
        "title": "비트코인 4만8천달러대로 후퇴…10년물 5.06%·7년물 입찰 5년 만에 최저 수요, 31일 FOMC 의사록",
        "url": "https://tokenpilot.tistory.com/88",
        "category": "코인 뉴스",
        "source": "12-30 10:03 정기 실행(보존 원고)"
      },
      {
        "date": "2026.12.30",
        "title": "테슬라 4분기 인도량 발표일(한국시간): 예상치 481,871대와 2026년 신기록 기준 483,901대",
        "url": "https://tokenpilot.tistory.com/87",
        "category": "미국 주식",
        "source": "12-30 08:15 별도 경로"
      },
      {
        "date": "2026.12.29",
        "title": "쿠바 공습 관련주 정리: 미국 방산주 상승분 반납, 크루즈주 하락과 환율별 수익률",
        "url": "https://tokenpilot.tistory.com/86",
        "category": "미국 주식",
        "source": "12-29 08:18 별도 경로"
      },
      {
        "date": "2026.12.28",
        "title": "트럼프 반도체 수출통제법 서명 없이 발효: 1월 1일 법률 성립과 엔비디아, 반도체주 영향 정리",
        "url": "https://tokenpilot.tistory.com/85",
        "category": "미국 주식",
        "source": "12-28 08:22 별도 경로"
      },
      {
        "date": "2026.12.27",
        "title": "이번주 미국 증시 일정 12월 28일~1월 1일 한국시간: FOMC 의사록, 반도체 수출통제법 서명 기한, 신정 휴장 총정리",
        "url": "https://tokenpilot.tistory.com/84",
        "category": "미국 주식",
        "source": "12-27 08:17 별도 경로"
      },
      {
        "date": "2026.12.26",
        "title": "2027년 FOMC 일정 한국시간 총정리: 12월 회의 없는 수정 일정·점도표·1월 금리인상 변수",
        "url": "https://tokenpilot.tistory.com/83",
        "category": "미국 주식",
        "source": "12-26 08:13 별도 경로"
      },
      {
        "date": "2026.12.25",
        "title": "SCHD 2026년 4분기 배당금 0.2798달러 역대 최대: 배당수익률 3.03%·1억 세후 배당금·VYM·JEPQ 비교",
        "url": "https://tokenpilot.tistory.com/82",
        "category": "미국 주식",
        "source": "12-25 08:15 별도 경로"
      },
      {
        "date": "2026.12.24",
        "title": "미국 11월 PCE 물가 3.8%·근원 3.4%(3년 최고): 1월 금리인상 확률 85%인데 뉴욕증시가 오른 이유",
        "url": "https://tokenpilot.tistory.com/81",
        "category": "미국 주식",
        "source": "12-24 08:17 별도 경로"
      },
      {
        "date": "2026.12.23",
        "title": "엔비디아 주가 4.6% 하락 이유: S&P 신용등급 AA- 강등과 미국 반도체 수출통제법(S. 6088) 통과, 트럼프 거부권 변수 정리",
        "url": "https://tokenpilot.tistory.com/80",
        "category": "미국 주식",
        "source": "12-23 08:18 별도 경로"
      },
      {
        "date": "2026.12.23",
        "title": "비트코인 4만8천달러 돌파…앤트로픽 양자 연구에 숏 스퀴즈, 23일 PCE·25일 옵션 만기",
        "url": "https://tokenpilot.tistory.com/79",
        "category": "코인 뉴스",
        "source": "12-23 07:15 정기 실행"
      }
    ],
    "notices": [
      "Search Console·AdSense는 2026-12-31 07:34~07:44에 Google 계정으로 직접 확인했습니다. 티스토리 노출·클릭·평균 순위는 최근 3개월(11/16~12/28) 값이고, 색인 수치는 12-28 갱신 보고서(114/18) 기준입니다. 사이트 3곳의 노출·클릭은 최근 3개월(9/29~12/28) 값이고, 색인 수치는 12-28 갱신 보고서 기준입니다.",
      "AdSense: tokenpilot.tistory.com은 12-13 09:28 재심사 요청 후 12-22 17:59 KST에 'Needs attention · Low value content'로 다시 미승인 판정됐습니다(요청 후 18일 경과, Ads.txt Not applicable). 12-31 07:43 재확인도 변동 없음. 추가 보강·재신청 여부는 성학 님 결정이 필요합니다. 같은 계정 사이트 6곳 중 승인(Ready)된 곳은 아직 없고 naejipmaryeon.tistory.com만 'Getting ready'입니다.",
      "GA4: 12-31 07:35~07:38 조회 — 정상 로딩. EZInvestDaily는 최근 28일(12/3~12/30) 활성 662명·조회 779회(12-30 보고 12/2~12/29 642·769 → 활성 +20·조회 +10), 7일(12/24~12/30) 활성 241명·조회 251회입니다. onulmaumtarot.kr는 28일 활성 317명·조회 669회(12-30 326·685 → 활성 -9·조회 -16)이고 7일 활성 0명·조회 0회 — 12-26~30 확인에 이어 12-31에도 0으로 여섯째 날 유입·조회가 끊긴 상태입니다(GA4 이상 감지 카드도 12-07 사용자·세션·조회 급감 표시). sajulens.kr은 12-18 PR #4로 사이트에 GA4 태그가 추가됐지만 12-31 조회에서도 이 계정의 GA4 계정·속성 어디에도 사주렌즈 웹 속성·스트림이 없어 수치가 잡히지 않습니다. pickmind.kr·amirer21.github.io·eu-spoon.vercel.app은 이 계정에 GA4 속성이 없습니다.",
      "Search Console은 onulmaumtarot.kr·sajulens.kr·pickmind.kr 3곳만 소유권이 확인돼 있고(3개월 클릭 207·노출 4,443·평균 11.0 / 20·182·19.3 / 37·102·24.1), amirer21.github.io는 속성 목록에는 있으나 12-31 조회에서도 '접근 권한 없음'이었습니다. eu-spoon.vercel.app은 속성 목록에 없습니다.",
      "누적 85건은 12-30 08:15 별도 경로(/87, 미국 주식 · 테슬라 4분기 인도량 발표일)와 12-30 10:03 정기 보존 원고(/88, 코인 뉴스 · 비트코인 4만8천달러대로 후퇴)가 더해진 수입니다(게시글 85개, sitemap 최대 /88·loc 97개). 12-31 07:00 정기 실행은 간편로그인으로 캡차 없이 로그인해 원고 입력·자동저장(07:12:52)·태그까지 마쳤으나 '공개 발행' 직후 DKAPTCHA 지도 캡차(텍스트 입력형, 문제 '뻘___우스')에 막혀 미발행으로 끝났습니다(8일 연속, 원고 work/2026-12-31/ 보존).",
      "sajulens.kr/fortune/daily/는 12-31 07:55 조회에서 '띠별 오늘의 운세 2026년 12월 31일 (목) — 기묘(己卯)일'로 오늘 자가 반영됐습니다. Daily fortune rebuild가 12-31 06:16:45~06:17:45 KST(run 52841694353)에 성공했고(예정 00:15보다 약 6시간 늦음), 12-30 하루 saju-web PR #11~#18 8건이 병합돼 마지막 푸시는 12-30 17:43(41adfd79, PR #18 질문권 셀프 환불)·프로덕션 배포 17:44 성공입니다(2027 토정비결·삼재·궁합 보강, 음력 생일 오류 수정, 2027 설날 화면, 결제 재개, 내 질문권 화면). saju-web #5(환불 요청 화면)는 계속 draft 미머지입니다. onulmaumtarot.kr은 12-30 하루 PR #10~#20 11건이 병합돼(2027 연애운 3카드 리딩·홈 첫 화면 정리·공유 페이지·이용권·셀프 환불, 마지막 푸시 12-30 17:34, 9a44541a) 열린 PR이 없고, PickMind는 12-31 02:15 PR #4(2026 마무리 & 2027 정미년 신년 심리테스트 3종) 병합·02:44 배포 트리거(5be4dcf9)로 신년 특집과 /new-year-2027-test/·/test/t53/~/t56/이 200입니다. amirer21.github.io는 12-30 08:28 PR #205(cc5600d6, Upstage JSON mode와 구조화 출력 비교) 병합 뒤 08:31 Pages 배포 성공, 최신 글은 'Upstage JSON mode와 구조화 출력 비교: 파싱 성공 다음에 검증할 것'이며, eu-spoon 마지막 푸시는 12-21 00:16 그대로입니다."
    ],
    "websites": {
      "checkedAt": "2026-12-31 07:40",
      "summary": {
        "total": 5,
        "online": 5,
        "avgMs": 292
      },
      "note": "접속 상태·응답 속도는 2026-12-31 07:40 KST에 직접 조회한 값이고(리다이렉트 포함·1회 측정), Google 검색(Search Console)·애드센스·GA4도 같은 날 07:34~07:44에 Google 계정으로 직접 확인했습니다. 노출·클릭·평균 순위는 최근 3개월(티스토리는 11/16~12/28, 사이트는 9/29~12/28 데이터) 값이고, 색인 수치는 12-28 갱신 보고서 기준입니다. 5곳 모두 HTTP 200으로 응답했습니다(평균 292ms). sajulens.kr의 오늘의 운세는 07:55 조회에서 '2026년 12월 31일 (목) 기묘(己卯)일'로 반영됐습니다 — Daily fortune rebuild가 12-31 06:16:45~06:17:45 KST(run 52841694353)에 성공했습니다(예정 00:15보다 약 6시간 늦음). saju-web은 12-30 하루 PR #11~#18 8건이 병합돼 마지막 푸시가 12-30 17:43(PR #18 질문권 셀프 환불, 41adfd79)이고 프로덕션 배포는 17:44에 성공했습니다. onulmaumtarot.kr은 12-30 하루 PR #10~#20 11건이 병합돼(2027 연애운 3카드 리딩·홈 정리·공유 페이지·이용권·셀프 환불) 마지막 푸시가 12-30 17:34(9a44541a)이고 열린 PR이 없습니다. amirer21.github.io는 12-30 08:28 PR #205(cc5600d6) 병합 후 08:31 Pages 배포에 성공했고, 최신 글은 'Upstage JSON mode와 구조화 출력 비교: 파싱 성공 다음에 검증할 것'입니다. PickMind는 12-31 02:15 PR #4(2026 마무리 & 2027 정미년 신년 심리테스트 3종)가 병합되고 02:44 배포 트리거(5be4dcf9) 뒤 홈에 '2026 마무리 & 2027 신년' 특집과 /new-year-2027-test/·/test/t53/~/t56/이 200으로 떴습니다. eu-spoon 마지막 푸시는 12-21 00:16 그대로입니다. onulmaumtarot.kr 207클릭·4,443노출·4.7%·11.0위(203·4,389·4.6%·11.1위에서 클릭 +4·노출 +54), 색인 131/미색인 118(리디렉션 75·발견됨 23·크롤링됨 19·404 1, 12-28 보고서), sajulens.kr 20·182·11.0%·19.3위(20·176·11.4%·19.5위에서 노출 +6·평균 0.2위 개선), 색인 28/39(noindex 21·redirect 10·canonical 2·crawled 1·discovered 5), pickmind.kr 37·102·36.3%·24.1위(38·105·36.2%·23.5위에서 클릭 -1·노출 -3·평균 0.6위 하락), 색인 6/2입니다. onulmaumtarot.kr GA4는 28일 317명·669회로 줄고 7일 활성 0명·조회 0회가 12-26~30 확인에 이어 12-31에도 이어졌습니다. saju-web #5만 draft 미머지로 남아 있습니다.",
      "sites": [
        {
          "id": "amirer21",
          "icon": "📝",
          "name": "개발 기술 블로그",
          "host": "amirer21.github.io",
          "url": "https://amirer21.github.io/",
          "repo": "amirer21/amirer21.github.io",
          "repoUrl": "https://github.com/amirer21/amirer21.github.io",
          "platform": "GitHub Pages",
          "status": 200,
          "ms": 129,
          "content": {
            "label": "최신 글",
            "title": "Upstage JSON mode와 구조화 출력 비교: 파싱 성공 다음에 검증할 것",
            "meta": "2026-12-30 08:28 푸시 · Pages 배포 성공",
            "url": "https://amirer21.github.io/ko/2026/ai/upstage-json-mode-structured-outputs-guide/"
          },
          "github": {
            "push": "2026-12-30 08:28",
            "commit": "docs: Upstage JSON mode와 구조화 출력 검증 가이드 (#205) — cc5600d6",
            "ci": "Pages 배포 성공",
            "ciTone": "green",
            "ciAt": "2026-12-30 08:31"
          },
          "searchConsole": {
            "registered": false,
            "status": "미등록",
            "note": "속성은 목록에 있으나 12-31 조회에서도 '접근 권한 없음'(소유권 미인증)"
          },
          "analytics": {
            "status": "미연결",
            "note": "이 사이트용 GA4 속성 없음(별도 계정 amirer21_github.io에는 '오늘의 마음 타로' 속성만 있음)"
          },
          "adsense": {
            "registered": false,
            "status": "미등록",
            "note": "AdSense 미등록"
          }
        },
        {
          "id": "euspoon",
          "icon": "🥣",
          "name": "한입기록",
          "host": "eu-spoon.vercel.app",
          "url": "https://eu-spoon.vercel.app/",
          "repo": "suimsoft-lab/eu-spoon",
          "repoUrl": "https://github.com/suimsoft-lab/eu-spoon",
          "platform": "Vercel",
          "status": 200,
          "ms": 89,
          "content": {
            "label": "화면",
            "title": "비회원 시작 화면·이유식 식단·기록 화면 정상 렌더링",
            "meta": "2026-12-31 07:40 확인 · 마지막 푸시 12-21 00:16",
            "url": "https://eu-spoon.vercel.app/"
          },
          "github": {
            "push": "2026-12-21 00:16",
            "commit": "feat: manage and persist ingredient records",
            "ci": "Vercel 자동 배포",
            "ciTone": "slate",
            "ciAt": null
          },
          "searchConsole": {
            "registered": false,
            "status": "미등록",
            "note": "속성 없음"
          },
          "analytics": {
            "status": "미연결",
            "note": "GA4 속성 없음"
          },
          "adsense": {
            "registered": false,
            "status": "미등록",
            "note": "AdSense 미등록"
          }
        },
        {
          "id": "tarot",
          "icon": "🔮",
          "name": "오늘의 마음 타로",
          "host": "www.onulmaumtarot.kr",
          "url": "https://www.onulmaumtarot.kr/",
          "repo": "suimsoft-lab/maum-tarot",
          "repoUrl": "https://github.com/suimsoft-lab/maum-tarot",
          "platform": "Vercel · 커스텀 도메인",
          "status": 200,
          "ms": 433,
          "content": {
            "label": "콘텐츠",
            "title": "무료 연애 타로·오늘의 타로 메인 화면과 2027 신년 타로·2027 연애운 3카드 리딩 노출",
            "meta": "2026-12-31 07:40 확인 · 마지막 푸시 12-30 17:34(PR #20 셀프 환불·PortOne 콘솔 연동)",
            "url": "https://www.onulmaumtarot.kr/"
          },
          "github": {
            "push": "2026-12-30 17:34",
            "commit": "PR #20 내 이용권에서 셀프 환불과 PortOne 콘솔 환불 자동 반영 (9a44541a) — 12-30 하루 PR #10~#20 11건 병합(2027 연애운 3카드 리딩·홈 첫 화면 정리·공유 페이지·이용권·셀프 환불), 열린 PR 없음",
            "ci": "Vercel 자동 배포",
            "ciTone": "slate",
            "ciAt": null
          },
          "searchConsole": {
            "registered": true,
            "property": "onulmaumtarot.kr",
            "period": "2026-09-29~12-28",
            "clicks": 207,
            "impressions": 4443,
            "ctr": "4.7%",
            "avgPosition": 11.0,
            "indexed": 131,
            "notIndexed": 118,
            "indexUpdated": "2026-12-28"
          },
          "analytics": {
            "status": "ok",
            "property": "maum-tarot",
            "activeUsers28d": 317,
            "activeUsers7d": 0,
            "views28d": 669,
            "views7d": 0,
            "views28dShort": false,
            "note": "12-31 07:36 조회 — 최근 28일(12/3~12/30) 활성 317명·조회 669회(12-30 326·685 → 활성 -9·조회 -16), 7일 활성 0명·조회 0회(12-26~30 확인에 이어 여섯째 날 0입니다). 이벤트 약 2.5K·최근 30분 활성 0. 세션 Direct 209·Organic Search 108·AI Assistant 12·Organic Social 6. GA4 이상 감지 카드는 12-07 사용자·세션·조회 급감을 표시합니다.",
            "asOf": "2026-12-31 07:36 조회"
          },
          "adsense": {
            "registered": true,
            "status": "Needs attention",
            "detail": "Low value content",
            "adsTxt": "Not found",
            "updated": "2026-11-15"
          }
        },
        {
          "id": "sajulens",
          "icon": "🌙",
          "name": "결운서 사주·운세",
          "host": "sajulens.kr",
          "url": "https://sajulens.kr/",
          "repo": "suimsoft-lab/saju-web",
          "repoUrl": "https://github.com/suimsoft-lab/saju-web",
          "platform": "Astro · Cloudflare",
          "status": 200,
          "ms": 360,
          "content": {
            "label": "운세",
            "title": "띠별 오늘의 운세 2026년 12월 31일 (목) — 기묘(己卯)일",
            "meta": "07:55 확인 · Daily fortune rebuild 12-31 06:16~06:17 성공(run 52841694353) — 오늘 자 반영",
            "url": "https://sajulens.kr/fortune/daily/"
          },
          "github": {
            "push": "2026-12-30 17:43",
            "commit": "PR #18 질문권 셀프 환불 (41adfd79) — 프로덕션 배포 17:44 성공 (12-30 하루 PR #11~#18 8건 병합: 2027 토정비결·삼재·궁합 보강, 음력 생일 오류 수정, 2027 설날 화면, 결제 재개·D1 이전, pnpm 고정, 내 질문권 화면)",
            "ci": "Daily fortune rebuild 성공",
            "ciTone": "green",
            "ciAt": "2026-12-31 06:17"
          },
          "searchConsole": {
            "registered": true,
            "property": "sajulens.kr",
            "period": "2026-09-29~12-28",
            "clicks": 20,
            "impressions": 182,
            "ctr": "11.0%",
            "avgPosition": 19.3,
            "indexed": 28,
            "notIndexed": 39,
            "indexUpdated": "2026-12-28"
          },
          "analytics": {
            "status": "미연결",
            "note": "12-18 23:22 PR #4로 GA4 측정 태그가 사이트에 붙었지만(12-31 확인), 이 계정의 GA4 계정·속성 어디에도 사주렌즈 웹 속성·스트림이 없어 수치가 잡히지 않습니다."
          },
          "adsense": {
            "registered": true,
            "status": "Needs attention",
            "detail": "Low value content",
            "adsTxt": "Not found",
            "updated": "2026-11-04"
          }
        },
        {
          "id": "pickmind",
          "icon": "🧠",
          "name": "PickMind 심리 테스트",
          "host": "pickmind.kr",
          "url": "https://pickmind.kr/",
          "repo": "suimsoft-lab/PickMind",
          "repoUrl": "https://github.com/suimsoft-lab/PickMind",
          "platform": "정적 배포",
          "status": 200,
          "ms": 450,
          "content": {
            "label": "콘텐츠",
            "title": "2026 마무리 & 2027 신년 특집 테스트 모음 — 신년 테스트 4개 페이지 노출",
            "meta": "2026-12-31 07:40 확인 · 마지막 푸시 12-31 02:44(PR #4 2026 마무리·2027 신년 테스트 3종)",
            "url": "https://pickmind.kr/"
          },
          "github": {
            "push": "2026-12-31 02:44",
            "commit": "PR #4 2026 마무리 & 2027 정미년 신년 심리테스트 추가 (cd5e0260) + 배포 트리거 5be4dcf9 — /new-year-2027-test/·/test/t53/~/test/t56/ 200",
            "ci": "정적 배포(02:44 푸시 후 홈 노출 확인)",
            "ciTone": "green",
            "ciAt": "2026-12-31 02:44"
          },
          "searchConsole": {
            "registered": true,
            "property": "pickmind.kr",
            "period": "2026-09-29~12-28",
            "clicks": 37,
            "impressions": 102,
            "ctr": "36.3%",
            "avgPosition": 24.1,
            "indexed": 6,
            "notIndexed": 2,
            "indexUpdated": "2026-12-28"
          },
          "analytics": {
            "status": "미연결",
            "note": "이 계정에 GA4 속성 없음"
          },
          "adsense": {
            "registered": true,
            "status": "Needs attention",
            "detail": "Low value content",
            "adsTxt": "Not found",
            "updated": "2026-11-24"
          }
        }
      ]
    }
  },
  "daycare": {
    "home": "서울 강동구",
    "checkedAt": "2026-12-30 11:37",
    "comparedTo": "2026-12-29",
    "account": {
      "registeredChildren": 0,
      "applications": 0,
      "message": "아이사랑 마이룸에 등록된 아동이 0명이라 입소대기 신청을 넣을 수 없습니다. 아동 등록 후 희망 어린이집을 최대 3곳까지 선택할 수 있습니다."
    },
    "summary": {
      "total": 9,
      "myeongil": 7,
      "jinhwang": 2,
      "waitingTotal": 630,
      "note": "0세반 정원에 여유가 있는 곳 6곳: 행복한(5자리, 단 전체 16/16 만실), 길동새순(3), 구립둔촌·이루니키즈(각 2), 엔젤·구립둔촌푸르지오(각 1). 12-30 점검은 정보공시에서 폐지가 완료된 2곳(아기랑놀이랑·이큐)을 제외한 조회 9곳 기준 대기 합계 630명(같은 9곳 전일 627 → ▲3: 엔젤 33→35·구립둔촌 205→207·구립둔촌푸르지오 88→89, 사랑 83→82·예맘 40→39)."
    },
    "centers": [
      {
        "name": "엔젤어린이집",
        "type": "가정",
        "road": "명일로",
        "address": "명일로",
        "walkLabel": "도보 1분",
        "walkMin": 1,
        "zero": {
          "capacity": 6,
          "enrolled": 5,
          "classes": 2
        },
        "total": {
          "capacity": 16,
          "enrolled": 16,
          "waiting": 35,
          "change": 2,
          "newSemester": 0
        }
      },
      {
        "name": "구립둔촌어린이집",
        "type": "국공립",
        "road": "명일로",
        "address": "명일로",
        "walkLabel": "도보 3분",
        "walkMin": 3,
        "zero": {
          "capacity": 6,
          "enrolled": 4,
          "classes": 2
        },
        "total": {
          "capacity": 90,
          "enrolled": 74,
          "waiting": 207,
          "change": 2,
          "newSemester": 20
        }
      },
      {
        "name": "사랑어린이집",
        "type": "민간",
        "road": "진황도로",
        "address": "진황도로",
        "walkLabel": "도보 4~5분",
        "walkMin": 4.5,
        "zero": {
          "capacity": 9,
          "enrolled": 9,
          "classes": 3
        },
        "total": {
          "capacity": 74,
          "enrolled": 55,
          "waiting": 82,
          "change": -1,
          "newSemester": 41
        }
      },
      {
        "name": "행복한어린이집",
        "type": "가정",
        "road": "진황도로",
        "address": "진황도로",
        "walkLabel": "도보 5~6분",
        "walkMin": 5.5,
        "zero": {
          "capacity": 15,
          "enrolled": 10,
          "classes": 6
        },
        "total": {
          "capacity": 16,
          "enrolled": 16,
          "waiting": 15,
          "change": 0,
          "newSemester": 0
        }
      },
      {
        "name": "예맘어린이집",
        "type": "민간",
        "road": "명일로",
        "address": "명일로",
        "walkLabel": "도보 6분",
        "walkMin": 6,
        "zero": {
          "capacity": 12,
          "enrolled": 12,
          "classes": 4
        },
        "total": {
          "capacity": 75,
          "enrolled": 46,
          "waiting": 39,
          "change": -1,
          "newSemester": 30
        }
      },
      {
        "name": "구립둔촌푸르지오어린이집",
        "type": "국공립",
        "road": "명일로",
        "address": "명일로",
        "walkLabel": "도보 7분",
        "walkMin": 7,
        "zero": {
          "capacity": 6,
          "enrolled": 5,
          "classes": 2
        },
        "total": {
          "capacity": 26,
          "enrolled": 25,
          "waiting": 89,
          "change": 1,
          "newSemester": 12
        }
      },
      {
        "name": "길동새순어린이집",
        "type": "가정",
        "road": "명일로",
        "address": "명일로12길",
        "walkLabel": "도보 7~8분",
        "walkMin": 7.5,
        "zero": {
          "capacity": 9,
          "enrolled": 6,
          "classes": 3
        },
        "total": {
          "capacity": 20,
          "enrolled": 19,
          "waiting": 18,
          "change": 0,
          "newSemester": 0
        }
      },
      {
        "name": "구립길동어린이집",
        "type": "국공립",
        "road": "명일로",
        "address": "명일로",
        "walkLabel": null,
        "walkMin": null,
        "zero": {
          "capacity": 6,
          "enrolled": 6,
          "classes": 2
        },
        "total": {
          "capacity": 27,
          "enrolled": 23,
          "waiting": 64,
          "change": 0,
          "newSemester": 14
        }
      },
      {
        "name": "이루니키즈어린이집",
        "type": "민간",
        "road": "명일로",
        "address": "명일로",
        "walkLabel": null,
        "walkMin": null,
        "zero": {
          "capacity": 6,
          "enrolled": 4,
          "classes": null
        },
        "total": {
          "capacity": 68,
          "enrolled": 68,
          "waiting": 81,
          "change": 0,
          "newSemester": 0
        }
      }
    ],
    "note": "12-30 11:37 점검(수요일)이 마지막 확인분입니다(오늘 12-31 11:30 회차는 실행 전). 아이사랑 입소대기 신청 페이지의 지역 선택 위젯이 정상 작동해 서울특별시>강동구>명일로·진황도로로 직접 조회했고, 명일로 소재의 아기랑놀이랑·이큐 2곳은 정보공개포털 공시에서 '폐지된 시설'로 확인돼 아이사랑 입소대기 검색에서 빠져 조회는 9곳(명일로 7·진황도로 2)입니다. 정원·현원·대기·신학기 모집 인원을 12-30 값으로 확인했습니다. 조회된 9곳 모두 현원 변동이 없어 정보공시 0세반 재확인은 생략했고(엔젤 6/5·구립둔촌 6/4·사랑 9/9 만실·행복한 15/10·예맘 12/12 만실·둔촌푸르지오 6/5·길동새순 9/6·구립길동 6/6 만실·이루니키즈 6/4), 신학기 모집 인원도 9곳 모두 변동 없습니다. 대기 변동은 엔젤 33→35(▲2)·구립둔촌 205→207(▲2)·구립둔촌푸르지오 88→89(▲1), 사랑 83→82(▼1)·예맘 40→39(▼1)로 조회 9곳 합계 627→630(▲3)입니다. 행복한어린이집은 전체 16/16 만실 유지(0세반 15/10)입니다. 마이룸 등록 아동 0명·대기 신청 0건은 변동 없습니다. 대기 인원은 전체 연령 합산입니다."
  },
  "naver": {
    "points": {
      "balance": 100,
      "lastEarned": {
        "amount": 50,
        "label": "네이처리퍼블릭 에멀젼 한달사용리뷰",
        "date": "2026-11-30 19:26"
      },
      "note": "잔액 100원은 12-03 19:01 마지막 확인 기준입니다. 12-04부터 네이버 영수증 보안 확인이 대기해 새 조회가 없습니다."
    },
    "pendingConfirmations": 0,
    "lastChecked": "2026-12-03 19:01",
    "nextCheck": "오늘 19:00 회차 — 네이버 로그인이 막혀 있으면 다시 조회하지 못합니다",
    "reviews": [
      {
        "product": "메가MGC커피 아메리카노(ICED)",
        "count": 2,
        "deadline": "2026-12-07",
        "expectedPoints": 0,
        "reason": "결제금액 3,000원 미만(1,560원·1,410원)이라 리뷰 적립 안내가 없습니다.",
        "awaiting": "기한(12-07)이 지났고 네이버 조회가 막혀 작성·미작성 여부를 확인하지 못했습니다."
      }
    ],
    "history": [
      {
        "date": "2026-11-30",
        "label": "에멀젼 한달사용리뷰 등록",
        "points": 50,
        "detail": "별점 5점 · 텍스트 124자 · 잔액 50원 → 100원"
      },
      {
        "date": "2026-11-26",
        "label": "에멀젼 리뷰 등록",
        "points": 50,
        "detail": "별점 5점 · 텍스트 86자 · 잔액 0원 → 50원"
      },
      {
        "date": "2026-11-08",
        "label": "메가MGC커피 2건 구매확정",
        "points": null,
        "detail": "리뷰 2건 작성 가능(기한 12-07) 열림"
      },
      {
        "date": "2026-10-31",
        "label": "에멀젼 구매확정",
        "points": 1345,
        "detail": "네이버플러스 멤버십 추가 384원 포함"
      }
    ],
    "note": "포인트 기준: 구매 3,000원 이상은 텍스트 리뷰 50원, 사진·동영상 리뷰 150원. 3,000원 미만 주문은 적립 안내가 없습니다. 12-30 19:06 점검도 조회하지 못했고(QR 코드 미스캔), 12-28 19:35 성학 님 '다시 열어줘' 요청으로 QR 코드(확인 숫자 62, 유효시간 약 3분)를 새로 띄웠으나 스캔 완료가 확인되지 않았습니다(마지막 성공 확인 12-03 19:01).",
    "blocked": {
      "since": "2026-12-04",
      "days": 28,
      "message": "네이버 로그인 세션이 풀린 뒤 12-04부터 28일째 주문·리뷰 조회를 못 하고 있습니다. 12-23 23:26 성학 님께서 영수증 보안 확인(해삼)을 마치셨고 12-28 19:35에는 요청으로 QR 코드 로그인을 새로 띄워 드렸으나(확인 숫자 62), 로그인 완료는 확인되지 않았습니다. 시간 되실 때 말씀해 주시면 QR 코드를 다시 띄워 드리고, 로그인되면 밀린 내역을 바로 확인합니다."
    }
  },
  "health": {
    "date": "2026-12-31",
    "dateLabel": "2026년 12월 31일 (목)",
    "weather": {
      "place": "서울 강동구",
      "low": "-9℃",
      "high": "3℃",
      "apparent": "-1℃ (체감 -1℃, 06:21)",
      "precip": "강수확률 65% (흐림, 오후 눈)",
      "sunrise": "07:45",
      "sunset": "17:22",
      "summary": "흐림·오후 눈, -9~3℃ · 적설 1~5cm · 대기질 보통(저녁 나쁨)",
      "dust": {
        "level": "보통",
        "pm10": 33,
        "pm25": 22,
        "measuredAt": "06시 강동구 측정소(천호1동 주민센터)",
        "outlook": "강동구 측정소(천호1동 주민센터, 1.83km) 06시 관측 PM10 33·PM2.5 22㎍/㎥로 1시간·24시간 등급 모두 '보통'입니다. 에어코리아 05시 발표 예보는 오늘 서울 PM10·PM2.5 '보통'(저녁엔 '나쁨' 예상, 오후 북서 기류 유입 후 밤부터 청정 기류로 해소), 내일(1/1) 전 권역 '좋음'입니다. 서울시 대기오염 주의보·경보는 발령이 없습니다."
      },
      "advice": "현재(06:21) -2℃·체감 -1℃, 최저 -9℃·낮 최고 3℃, 강수확률 65%로 흐리다가 오후에 눈이 옵니다. Apple Weather 시간대 예보는 14시 눈 39%·15시 53%·16시 49%로 가장 높고, 기상청(12-31 06:00)은 낮 12~15시부터 늦은 오후 15~18시 사이 서울에 비 또는 눈(적설 1~5cm·강수량 5mm 미만)이 오고 빙판길·도로 살얼음이 많으며 밤부터 순간풍속 55km/h 안팎 강풍이 분다고 알렸습니다. 06:00 현재 서울에 발표·발효 중인 기상특보는 없습니다. 내일(1/1)은 맑음 -13℃/-6℃(기상청 서울 아침 -14℃·낮 -8℃, 오늘보다 10℃가량 급락, 체감 -20℃)로 한파특보 발표 가능성이 있고, 모레(1/2) 서울 아침 -10℃·낮 -4℃입니다."
    },
    "course": {
      "name": "국립현대미술관 서울(MMCA 서울) 실내 관람 코스",
      "subtitle": "집 → 5호선 둔촌동역 → 광화문역 2번 출구 → 도보 약 14분(816m) → 국립현대미술관 서울 → 《서도호》·《읽기의 기술》 + 무료 전시",
      "steps": 8000,
      "distance": "약 4.1~5.6km ≒ 약 5,700~7,700보(추정) · 지하철 도보 왕복 1.63km(약 2,200보) + 미술관 실내 약 2.5~4km(3,500~5,500보) (보폭·동선 가정, 실측 아님)",
      "open": "12월 31일 목요일 10:00~18:00 정상 개관 · 입장 마감 17:00(외부 안내, 공식 문구 미확인) · 내일 1월 1일 휴관 · 《서도호》 8,000원·《읽기의 기술》 2,000원·무료 전시 2개(유료 둘 다 볼 경우 합계 10,000원)",
      "access": "집(서울 강동구)→둔촌동역 도보 약 14분 → 5호선 방화 방면 16정거장 33분 → 광화문역 2번 출구 → 도보 816m·14분 → 미술관 (총 약 48분·18.5km, Google Maps 12-31 10:00 출발 기준) · 3호선 안국역 1번 출구 도보 764m · 운임 미확인",
      "highlights": [
        "국립현대미술관 서울 공식 관람정보 페이지(www.mmca.go.kr)에서 12월 31일(목) 10:00~18:00 정상 개관을 확인했습니다. 서울 종로구 삼청로 30, 휴관일은 1월 1일·설날·추석이라 내일(1/1)은 휴관이니 오늘이 연말 마지막 관람일이고, 2026년 임시휴관일(9/8·12/1)에도 해당하지 않습니다. 입장 마감 시각은 공식 페이지에 별도 명시가 없고 외부 안내는 관람 종료 1시간 전(17:00)으로 일관됩니다.",
        "전시는 《서도호》 8,000원(1시간 회차제, B1 3·4·5전시실·서울박스·2F MMCA 스튜디오, 2026-08-27~2027-02-09), 《읽기의 기술》 2,000원(B1 6·7전시실·전시마당, 2026-11-27~2027-04-11), 《서도호의 현장들》 무료(B1 MMCA영상관, ~2027-01-10), 《그래도 해보던 날들》 무료(MMCA 아이공간, ~2027-02-28)입니다. 유료 전시 2개를 다 보면 10,000원이고, 수·토 야간개장(18~21시) 무료·매월 마지막 수요일 무료는 목요일인 오늘 해당하지 않습니다.",
        "5호선 둔촌동역에서 방화 방면 16정거장 33분 직행 후 광화문역 2번 출구에서 도보 816m·14분, 총 약 48분·18.5km입니다(Google Maps 12-31 10:00 출발 기준). 3호선 안국역 1번 출구에서 도보 764m, 중앙보훈병원역(9호선) 경유는 약 62분으로 더 깁니다.",
        "오후 14~16시 눈 확률이 39~53%로 가장 높고 서울 예상 적설은 1~5cm(기상청 12-31 06:00)라, 비·눈이 오기 전인 오전~낮 12시 전(개관 직후~13시)에 입장하는 것이 좋습니다. 빙판길·도로 살얼음과 밤부터 부는 강풍(순간풍속 55km/h 안팎)에 유의하세요.",
        "지하철 도보 왕복 1.63km(약 2,200보)에 미술관 실내(지하 3개 전시실·서울박스·2층 스튜디오·영상관) 약 2.5~4km(3,500~5,500보)를 더하면 약 4.1~5.6km ≒ 약 5,700~7,700보로 추정합니다(보폭·동선 가정, 공식 수치 아님). 8,000보에 못 미칠 수 있으니 전시를 천천히 한 바퀴 더 돌거나 귀가길 도보로 보충하세요.",
        "사진 2장(Google Maps 방문자 업로드 대표 이미지, 계절·전시 구성은 실제와 다를 수 있음): downloads/2026-12-31-mmca-seoul-1.jpg(외관·서울박스 광장), downloads/2026-12-31-mmca-seoul-2.jpg(내부 전시실 작품)."
      ],
      "mapUrl": "https://maps.google.com/?cid=18118236120373634053",
      "badge": "오늘 추천 · 실내 · 눈·한파 피해"
    },
    "indoor": {
      "name": "국립현대미술관 서울 《서도호》·《읽기의 기술》 + 무료 전시 2개 — 코스 전체 실내",
      "hours": "10:00~18:00 · 입장 마감 17:00(외부 안내) · 내일 1/1 휴관 · 유료 합계 10,000원(서도호 8,000 + 읽기의 기술 2,000)",
      "access": "코스와 같은 국립현대미술관 서울(종로구 삼청로 30) 내부 — B1 3~7전시실·서울박스·2F MMCA 스튜디오·MMCA영상관·아이공간",
      "reason": "오후 14~16시 눈 확률 39~53%·적설 1~5cm와 밤부터 강풍, 내일 -14℃ 한파 예고에 맞춰 전체가 실내인 국립현대미술관 서울을 골랐습니다. 연말 마지막 개관일(내일 1/1 휴관)이고 5호선 직행으로 갈 수 있어 《서도호》와 《읽기의 기술》, 무료 전시를 함께 보는 실내 코스입니다.",
      "badge": "실내 휴식",
      "advice": "미술관 전체가 실내라 눈·바람을 피해 다닐 수 있습니다. 다만 실내 관람만으로는 8,000보에 못 미칠 수 있으니 전시를 천천히 돌거나 귀가 때 광화문역에서 충분히 걷고 집 근처 실내 걷기로 보충하세요. 비·눈 오기 전 오전~낮 12시 전 입장이 좋고, 나올 때 오후 3시 전후 눈·빙판길과 강풍에 유의하세요."
    },
    "wrist": {
      "time": "22:30",
      "targetSteps": 8000,
      "reward": 100,
      "expiry": "당일 자정 소멸",
      "note": "오늘 22:30 알림이 예정돼 있습니다. 국립현대미술관 서울 실내 관람 코스는 약 5,700~7,700보 추정이라 8,000보 목표에 다소 못 미칠 수 있으니, 눈·빙판길에 주의해 다녀오시고 자정 전에 손목닥터9988에서 100p를 받아 두세요. 자정이 지나면 사라집니다."
    },
    "note": "날씨·대기질은 2026-12-31 06:21~06:24 아침 브리핑 조회 기준입니다. 날씨 Apple Weather(특보는 기상청 통보문 12-31 06:00), 대기질 AirKorea 강동구 측정소 06시 관측·에어코리아 05시 예보. 국립현대미술관 서울 관람 시간·전시·관람료는 공식 홈페이지(www.mmca.go.kr), 접근 경로·이동 시간은 Google Maps·Kakao Map으로 확인했고, 도보 거리·걸음수는 가정에 따른 추정치입니다."
  },
  "schedule": {
    "date": "2026-12-31",
    "items": [
      {
        "time": "06:23",
        "title": "☀️ 아침 브리핑",
        "detail": "날씨·대기질·오늘 일정·8천보 코스(국립현대미술관 서울) 브리핑",
        "today": "done",
        "todayLabel": "오늘 완료",
        "tone": "green",
        "lastRun": "2026-12-31 06:28",
        "action": "☀️ 아침 브리핑"
      },
      {
        "time": "07:00",
        "title": "🪙 티스토리 블로그 자동 발행",
        "detail": "발행 단계 DKAPTCHA 캡차로 미발행(8일 연속) — 원고는 work/2026-12-31/ 보존",
        "today": "blocked",
        "todayLabel": "캡차 대기",
        "tone": "amber",
        "lastRun": "2026-12-31 07:27",
        "action": "🪙 티스토리 암호화폐 블로그 자동 운영"
      },
      {
        "time": "07:30",
        "title": "🖥️ 비서실 대시보드 갱신",
        "detail": "사이트 5곳·블로그·어린이집·날씨 최신화 후 GitHub Pages 배포",
        "today": "done",
        "todayLabel": "오늘 완료",
        "tone": "green",
        "lastRun": "2026-12-31 08:00",
        "action": "🖥️ 비서실 대시보드 일일 갱신"
      },
      {
        "time": "11:30",
        "title": "🏫 어린이집 대기 현황 점검",
        "detail": "명일로·진황도로 11곳 정원·현원·대기·0세반 확인",
        "today": "upcoming",
        "todayLabel": "11:30 예정",
        "tone": "cyan",
        "lastRun": "2026-12-30 11:37",
        "action": "🏫 명일로 어린이집 대기 현황 점검"
      },
      {
        "time": "19:00",
        "title": "🛍️ 네이버 주문·리뷰 점검",
        "detail": "네이버 로그인 차단으로 12-04부터 조회 못 함(28일째) · 12-30 19:06 점검도 미조회",
        "today": "blocked",
        "todayLabel": "조회 차단",
        "tone": "amber",
        "lastRun": "2026-12-30 19:06",
        "action": "🛍️ 네이버 주문 점검"
      },
      {
        "time": "22:30",
        "title": "🏃 손목닥터9988 포인트 알림",
        "detail": "당일 8,000보 100p 자정 소멸 전 수령 알림",
        "today": "upcoming",
        "todayLabel": "22:30 예정",
        "tone": "cyan",
        "lastRun": "2026-12-30 22:36",
        "action": "🏃 손목닥터9988 포인트 적립 알림"
      },
      {
        "time": "매달 25일",
        "title": "📱 SKT VIP PICK·리필쿠폰 점검",
        "detail": "매달 25일 10:00 정기 점검 등록(첫 실행 2027-01-25) — 이번 달 VIP PICK 미사용·리필 쿠폰 만료 알림. 오늘(12-31) 마감 혜택: SKT 12월 VIP PICK(12/12 미사용)·휴가샵 2,000P·정부24 고효율가전 구매비용 지원사업",
        "today": "upcoming",
        "todayLabel": "매달 25일",
        "tone": "cyan",
        "lastRun": "없음 (첫 실행 2027-01-25)",
        "action": "📱 SKT VIP PICK·리필쿠폰 점검"
      }
    ]
  },
  "tasks": [
    {
      "id": "adsense-review",
      "title": "AdSense 재심사 미승인 — 보강·재신청 결정 대기",
      "tone": "amber",
      "tab": "blog",
      "due": null,
      "status": "결정 대기",
      "detail": "12-13 09:28 고정 페이지·공지 보강 후 재심사 요청 → 12-22 17:59 KST 'Needs attention · Low value content'로 다시 미승인 판정(요청 후 18일 경과, Ads.txt Not applicable). 12-31 07:43 확인도 변동 없음. 추가 보강 후 재신청할지 성학 님 결정이 필요합니다."
    },
    {
      "id": "tistory-publish-captcha",
      "title": "티스토리 12-31 글 발행 단계 DKAPTCHA 캡차 (8일 연속)",
      "tone": "amber",
      "tab": "blog",
      "due": "2026-12-31",
      "status": "대기",
      "detail": "12-31 07:00 정기 실행은 카카오 간편로그인 클릭 한 번으로 캡차 없이 로그인해 에디터 입력(H2 8·표 2·li 26·a 17, 본문 3,046자)·자동저장(07:12:52)·태그 8개까지 마친 뒤 '공개 발행' 직후 DKAPTCHA 지도 캡차(텍스트 입력형, 문제 '뻘___우스')가 떠 미발행으로 끝났습니다(원고 work/2026-12-31/ 보존, 제목 '비트코인 4만8천달러 지킨 숏 청산…FOMC 의사록 '거의 모두 추가 인상', 1월 인상 확률 85%'). 12-24~30에 이어 8일 연속이며, 07:16~07:26 10분 핸드오버 대기는 답이 없어 07:27 세션을 닫았습니다. 지금은 열린 캡차 화면이 없습니다."
    },
    {
      "id": "naver-security",
      "title": "네이버 로그인 차단 — QR 코드 로그인 대기",
      "tone": "red",
      "tab": "naver",
      "due": null,
      "status": "필요",
      "detail": "12-04부터 28일째 19:00 주문·리뷰 점검이 멈춰 있습니다(12-30 19:06 점검도 조회 못 함). 12-23 23:26 영수증 보안 확인(해삼)은 통과했고 12-28 19:35 요청으로 QR 코드 로그인을 새로 띄워 드렸으나(확인 숫자 62) 스캔 완료가 확인되지 않았습니다. 시간 되실 때 다시 말씀해 주시면 QR 코드를 새로 띄워 드리고, 로그인되면 밀린 내역을 바로 확인합니다."
    },
    {
      "id": "child-register",
      "title": "아이사랑 아동 등록 + 희망 어린이집 3곳 선택",
      "tone": "red",
      "tab": "daycare",
      "due": null,
      "status": "필요",
      "detail": "마이룸 등록 아동 0명, 대기 신청 0건. 아동 등록 없이는 입소대기 신청을 넣을 수 없습니다."
    },
    {
      "id": "review-mega",
      "title": "메가MGC커피 아메리카노 리뷰 2건",
      "tone": "slate",
      "tab": "naver",
      "due": "2026-12-07",
      "status": "기한 지남",
      "detail": "기한(2026-12-07)이 지났고 네이버 조회가 막혀 작성·미작성 여부를 확인하지 못했습니다. 예상 적립은 0원입니다."
    },
    {
      "id": "ga4-sc",
      "title": "GA4 ↔ Search Console 속성 연결",
      "tone": "slate",
      "tab": "blog",
      "due": null,
      "status": "대기",
      "detail": "GA4 보고서는 12-31에도 정상 로딩됐지만, Search Console 연결 권장 카드는 EZInvestDaily·maum-tarot 두 속성에 계속 미연결로 떠 있습니다."
    },
    {
      "id": "amirer-sc",
      "title": "amirer21.github.io Search Console 소유권 인증",
      "tone": "slate",
      "tab": "blog",
      "due": null,
      "status": "대기",
      "detail": "속성은 Search Console 목록에 있지만 12-31 조회에서도 '접근 권한 없음'이라 검색 성과가 잡히지 않습니다(HTML 파일 인증 방식)."
    },
    {
      "id": "sajulens-ga4",
      "title": "sajulens.kr GA4 속성 확인",
      "tone": "slate",
      "tab": "blog",
      "due": null,
      "status": "대기",
      "detail": "12-18 23:22 saju-web PR #4 머지로 sajulens.kr 페이지에 GA4 측정 태그가 붙었지만, 12-31 확인에서도 이 Google 계정의 GA4 계정·속성 어디에도 사주렌즈 웹 속성·스트림이 보이지 않아 수치가 잡히지 않습니다. 측정 ID가 어느 계정 속성인지 확인이 필요합니다."
    },
    {
      "id": "pickmind-ads",
      "title": "사이트 5곳 Ads.txt 'Not found' · Low value content",
      "tone": "amber",
      "tab": "blog",
      "due": null,
      "status": "확인",
      "detail": "pickmind.kr·onulmaumtarot.kr·sajulens.kr·babyready.kr 4곳이 'Needs attention · Low value content'(Ads.txt Not found), tokenpilot.tistory.com도 12-22 17:59 재심사 미승인으로 'Needs attention · Low value content'고, naejipmaryeon.tistory.com만 'Getting ready'입니다(12-31 07:43 확인 변동 없음)."
    }
  ],
  "links": [
    {
      "icon": "🪙",
      "label": "블로그",
      "sub": "tokenpilot.tistory.com",
      "url": "https://tokenpilot.tistory.com/"
    },
    {
      "icon": "🔍",
      "label": "Search Console",
      "sub": "색인·검색 성과",
      "url": "https://search.google.com/search-console"
    },
    {
      "icon": "📈",
      "label": "GA4",
      "sub": "방문 분석",
      "url": "https://analytics.google.com/"
    },
    {
      "icon": "💰",
      "label": "AdSense",
      "sub": "심사·수익",
      "url": "https://www.google.com/adsense/"
    },
    {
      "icon": "🏫",
      "label": "아이사랑",
      "sub": "입소대기 신청",
      "url": "https://www.childcare.go.kr/?menuno=176"
    },
    {
      "icon": "🛍️",
      "label": "네이버페이",
      "sub": "주문·배송 내역",
      "url": "https://pay.naver.com/pc/history?page=1"
    },
    {
      "icon": "✍️",
      "label": "작성 가능한 리뷰",
      "sub": "네이버 쇼핑",
      "url": "https://shopping.naver.com/my/writable-reviews"
    },
    {
      "icon": "🖼️",
      "label": "국립현대미술관 서울 산책",
      "sub": "오늘 걷기 코스 · 지도",
      "url": "https://maps.google.com/?cid=18118236120373634053"
    }
  ],
  "footer": {
    "nextUpdates": [
      {
        "time": "오늘 11:30",
        "label": "어린이집 대기 현황 점검"
      },
      {
        "time": "오늘 19:00",
        "label": "네이버 주문·리뷰 점검(로그인 차단)"
      },
      {
        "time": "오늘 22:30",
        "label": "손목닥터9988 포인트 알림"
      },
      {
        "time": "내일 06:23",
        "label": "아침 브리핑"
      },
      {
        "time": "내일 07:00",
        "label": "티스토리 블로그 자동 발행"
      },
      {
        "time": "1월 25일 10:00",
        "label": "SKT VIP PICK·리필쿠폰 점검(첫 실행)"
      }
    ],
    "note": "이 페이지는 data/dashboard.json 하나만 갱신하면 내용이 바뀌는 정적 대시보드입니다. 매일 07:30 정기 액션이 자동 갱신합니다."
  }
};
