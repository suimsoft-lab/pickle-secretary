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
    "updatedAt": "2026-12-02T16:05:00+09:00",
    "updatedDateLabel": "2026년 12월 2일 (수)",
    "updatedTimeLabel": "16:05",
    "sourceNote": "2026-12-02 11:30 어린이집 점검 및 07:14 티스토리 36호 발행 완료 기준"
  },
  "kpis": [
    {
      "id": "blog",
      "icon": "🪙",
      "label": "블로그 누적",
      "value": "36",
      "unit": "건",
      "sub": "색인 40건 · 노출 146회",
      "tone": "cyan",
      "tab": "blog"
    },
    {
      "id": "daycare",
      "icon": "🏫",
      "label": "어린이집 추적",
      "value": "11",
      "unit": "곳",
      "sub": "명일로 9곳 · 진황도로 2곳",
      "tone": "violet",
      "tab": "daycare"
    },
    {
      "id": "naver",
      "icon": "🛍️",
      "label": "네이버페이 포인트",
      "value": "100",
      "unit": "원",
      "sub": "구매확정 대기 0건",
      "tone": "green",
      "tab": "naver"
    },
    {
      "id": "schedule",
      "icon": "📌",
      "label": "오늘 스케줄",
      "value": "5",
      "unit": "건",
      "sub": "06:23 ~ 22:30",
      "tone": "amber",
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
    "totalPosts": 36,
    "latest": {
      "date": "2026-12-02T07:14:00+09:00",
      "dateLabel": "2026.12.02 07:14",
      "title": "앤트로픽 AI '암호 해독'에 비트코인 5만7,800달러 급락…양자컴퓨터가 지갑 뚫나",
      "url": "https://tokenpilot.tistory.com/36",
      "category": "코인 뉴스",
      "chars": 3782,
      "series": "정기 실행",
      "verified": "편집기 원문과 공개 페이지 본문 대조 불일치 0건"
    },
    "stats": [
      {
        "label": "누적 발행",
        "value": "36",
        "unit": "건",
        "hint": "2026-12-02 07:14 기준",
        "trend": "up"
      },
      {
        "label": "색인된 페이지",
        "value": "40",
        "unit": "건",
        "hint": "미색인 13건 · 12-01 대비 유지",
        "trend": "flat"
      },
      {
        "label": "검색 노출",
        "value": "146",
        "unit": "회",
        "hint": "최근 3개월 · 클릭 1 · CTR 0.7%",
        "trend": "up"
      },
      {
        "label": "평균 순위",
        "value": "11.9",
        "unit": "위",
        "hint": "최근 3개월 (12-01 11.6위)",
        "trend": "down"
      },
      {
        "label": "GA4 활성 사용자",
        "value": "86",
        "unit": "명",
        "hint": "최근 28일 · 조회 237회",
        "trend": "up"
      },
      {
        "label": "GA4 활성 사용자",
        "value": "25",
        "unit": "명",
        "hint": "최근 7일 · 세션 Direct 42·Organic 20",
        "trend": "flat"
      }
    ],
    "indexing": {
      "indexed": 40,
      "notIndexed": 13,
      "reportUpdated": "2026-11-27",
      "previous": {
        "indexed": 24,
        "notIndexed": 21,
        "label": "11-27 ~ 11-30"
      },
      "reasons": [
        {
          "label": "대체 페이지(정규 태그)",
          "count": 5
        },
        {
          "label": "발견됨 - 색인 안 됨",
          "count": 5
        },
        {
          "label": "robots.txt 차단",
          "count": 2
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
      "note": "11-27~11-30 내내 24/21로 정체하던 색인이 12-01 보고서에서 40/13으로 개선되었습니다. '색인 생성 요청'은 별도로 실행하지 않았고, 구글이 재크롤링하며 늘어난 것으로 보입니다(원인 미확인)."
    },
    "searchConsole": {
      "period": "최근 3개월 (2026-11-16 ~ 11-29 데이터)",
      "clicks": 1,
      "impressions": 146,
      "ctr": "0.7%",
      "avgPosition": 11.9,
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
          "query": "델 실적 발표 시간",
          "clicks": 0,
          "impressions": 6
        },
        {
          "query": "dell 실적 발표 시간",
          "clicks": 0,
          "impressions": 5
        },
        {
          "query": "dell 실적발표일",
          "clicks": 0,
          "impressions": 3
        }
      ],
      "note": "클릭 1건은 11-23 별도 발행한 /23 델 실적 프리뷰에서 나왔습니다. 신규 글(/34·/35·/36) 유입은 아직 데이터에 미반영입니다."
    },
    "ga4": {
      "property": "EZInvestDaily",
      "last28": {
        "activeUsers": 86,
        "views": 237,
        "sessions": 128,
        "organic": 41,
        "direct": 87
      },
      "last7": {
        "activeUsers": 25,
        "views": 97,
        "sessions": 65,
        "organic": 22,
        "direct": 43
      },
      "note": "최근 28일은 12-01 기록(81명·230조회) 대비 증가. Search Console 속성 연결은 여전히 미연결입니다."
    },
    "adsense": {
      "site": "tokenpilot.tistory.com",
      "status": "Getting ready",
      "days": 15,
      "since": "2026-11-17",
      "adsTxt": "Not applicable",
      "updated": "2026-11-17 14:25",
      "note": "심사 신청 후 15일째 'Getting ready' 유지, Status details 없음. 12-02 새벽 같은 AdSense 계정에 naejipmaryeon.tistory.com이 새로 추가되었습니다. pickmind.kr은 Ads.txt Not found 유지.",
      "others": [
        {
          "site": "naejipmaryeon.tistory.com",
          "status": "Getting ready",
          "adsTxt": "Not applicable",
          "change": "12-02 00:53 티스토리 연동 추가"
        },
        {
          "site": "pickmind.kr",
          "status": "Needs attention · Low value content",
          "adsTxt": "Not found",
          "change": "11-24 Authorized → Not found"
        },
        {
          "site": "babyready.kr",
          "status": "Getting ready",
          "adsTxt": "Authorized",
          "change": ""
        },
        {
          "site": "sajulens.kr",
          "status": "Needs attention · Low value content",
          "adsTxt": "—",
          "change": ""
        },
        {
          "site": "onulmaumtarot.kr",
          "status": "Needs attention · Low value content",
          "adsTxt": "—",
          "change": ""
        }
      ]
    },
    "recentPosts": [
      {
        "date": "2026.12.02",
        "title": "앤트로픽 AI '암호 해독'에 비트코인 5만7,800달러 급락…양자컴퓨터가 지갑 뚫나",
        "url": "https://tokenpilot.tistory.com/36",
        "category": "코인 뉴스",
        "source": "정기 실행"
      },
      {
        "date": "2026.12.01",
        "title": "디지털자산기본법 12월 3일 공청회…'찬성 0명' 거래소 지분 20%, 업비트·빗썸은 어떻게 되나",
        "url": "https://tokenpilot.tistory.com/35",
        "category": "가상자산 정책·세금",
        "source": "정기 실행"
      },
      {
        "date": "2026.11.30",
        "title": "비트코인 11월 23% 하락…12월 전망 가를 고용보고서·FOMC·MSCI 편출",
        "url": "https://tokenpilot.tistory.com/34",
        "category": "코인 뉴스",
        "source": "정기 실행"
      },
      {
        "date": "2026.11.29",
        "title": "트럼프 코인 WLFI 56% 폭락, 업비트 22.8원…USD1 0.94달러까지 밀린 이유 3가지",
        "url": "https://tokenpilot.tistory.com/33",
        "category": "코인 뉴스",
        "source": "정기 실행"
      },
      {
        "date": "2026.11.28",
        "title": "디지털자산법 '거래지원보고서' 의무…업비트 302개 코인 1년 내 보고서, 알트코인 상장폐지 쏟아지나",
        "url": "https://tokenpilot.tistory.com/32",
        "category": "가상자산 정책·세금",
        "source": "정기 실행"
      },
      {
        "date": "2026.11.27",
        "title": "미국 블랙프라이데이 주식 정리: 조기폐장 한국시간 28일 새벽 3시, 최근 9년 소매주 패턴과 XRT·월마트·아마존 체크포인트",
        "url": "https://tokenpilot.tistory.com/31",
        "category": "미국 주식",
        "source": "별도 작업"
      },
      {
        "date": "2026.11.27",
        "title": "한국은행 기준금리 3.25% 인상, 2년 만에 최고…대출이자·코인 자금 달라지는 것 4가지",
        "url": "https://tokenpilot.tistory.com/30",
        "category": "코인 뉴스",
        "source": "정기 실행"
      }
    ],
    "notices": [
      "공개 페이지 최상단에 모햇 투자상품 광고 카드가 노출됩니다(12-01 보험에 이어 세 번째 유형, 애드센스 심사 전 티스토리 지면 추정).",
      "GA4 홈의 'Search Console 속성 연결' 권장 카드가 계속 노출됩니다(미연결, 약 1분 설정).",
      "GA4 Reports snapshot이 빈 상태(템플릿 미선택)입니다."
    ]
  },
  "daycare": {
    "home": "서울 강동구",
    "checkedAt": "2026-12-02 11:30",
    "comparedTo": "2026-12-01",
    "account": {
      "registeredChildren": 0,
      "applications": 0,
      "message": "아이사랑 마이룸에 등록된 아동이 0명이라 입소대기 신청을 넣을 수 없습니다. 아동 등록 후 희망 어린이집을 최대 3곳까지 선택할 수 있습니다."
    },
    "summary": {
      "total": 11,
      "myeongil": 9,
      "jinhwang": 2,
      "note": "0세반 정원에 여유가 있는 곳: 길동새순(3명), 구립둔촌·이루니키즈(각 2명), 엔젤·구립둔촌푸르지오(각 1명). 행복한은 0세반 증설(15명/10명) 후 전체 1자리만 남음."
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
          "waiting": 32,
          "change": -1,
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
          "enrolled": 73,
          "waiting": 214,
          "change": -2,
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
          "waiting": 87,
          "change": 2,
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
          "enrolled": 15,
          "waiting": 14,
          "change": -3,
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
          "waiting": 48,
          "change": -2,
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
          "waiting": 88,
          "change": 1,
          "newSemester": 11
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
          "waiting": 17,
          "change": 1,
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
          "classes": null
        },
        "total": {
          "capacity": 27,
          "enrolled": 22,
          "waiting": 59,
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
          "waiting": 84,
          "change": 0,
          "newSemester": 0
        }
      },
      {
        "name": "아기랑놀이랑어린이집",
        "type": "가정",
        "road": "명일로",
        "address": "명일로",
        "walkLabel": null,
        "walkMin": null,
        "zero": null,
        "total": {
          "capacity": 19,
          "enrolled": 0,
          "waiting": 0,
          "change": 0,
          "newSemester": 8
        }
      },
      {
        "name": "이큐어린이집",
        "type": "가정",
        "road": "명일로",
        "address": "명일로",
        "walkLabel": null,
        "walkMin": null,
        "zero": null,
        "total": {
          "capacity": 20,
          "enrolled": 0,
          "waiting": 1,
          "change": 0,
          "newSemester": 0
        }
      }
    ],
    "note": "12-02 11:30 점검 기준입니다. 행복한어린이집은 0세반이 4개 반(12/8)에서 6개 반(15/10)으로 증설되었고 전체 잔여석이 1자리로 줄었습니다. 대기 인원은 전체 연령 합산이며, 괄호는 전일(12-01) 대비 증감입니다."
  },
  "naver": {
    "points": {
      "balance": 100,
      "lastEarned": {
        "amount": 50,
        "label": "네이처리퍼블릭 에멀젼 한달사용리뷰",
        "date": "2026-11-30 19:26"
      },
      "note": "11-26 적립 50원에 이어 11-30 한달사용리뷰 50원이 더해져 잔액 100원입니다."
    },
    "pendingConfirmations": 0,
    "lastChecked": "2026-12-01 19:02",
    "nextCheck": "오늘 19:00 정기 점검",
    "reviews": [
      {
        "product": "메가MGC커피 아메리카노(ICED)",
        "count": 2,
        "deadline": "2026-12-07",
        "expectedPoints": 0,
        "reason": "결제금액 3,000원 미만(1,560원·1,410원)이라 리뷰 적립 안내가 없습니다.",
        "awaiting": "작성 여부 결정 대기 (2026-11-26부터 · D-5)"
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
    "note": "포인트 기준: 구매 3,000원 이상은 텍스트 리뷰 50원, 사진·동영상 리뷰 150원. 3,000원 미만 주문은 적립 안내가 없습니다."
  },
  "health": {
    "date": "2026-12-02",
    "dateLabel": "2026년 12월 2일 (수)",
    "weather": {
      "place": "서울 강동구",
      "low": "2~3℃",
      "high": "14~16℃",
      "apparent": "3~14℃",
      "precip": "밤 60% (5~20mm)",
      "sunrise": "07:27",
      "sunset": "17:13",
      "summary": "낮까지 맑다 밤(18~24시)부터 약한 비 · 일교차 큼",
      "dust": {
        "level": "좋음",
        "pm10": 17,
        "pm25": 10,
        "measuredAt": "06시 강동구 측정소",
        "outlook": "오늘 서울 예보 '보통', 낮 동안 대기 깨끗함"
      },
      "advice": "낮까지 대기가 맑고 깨끗해 걷기 좋습니다. 밤부터 비 소식이 있으니 낮 산책을 추천드려요."
    },
    "course": {
      "name": "반포한강공원 수변 코스",
      "subtitle": "달빛광장 · 세빛섬 · 동작대교 남단",
      "steps": 10000,
      "distance": "왕복 약 7.6km (단축 시 동작역 귀가 약 4.2km · 약 5,800보)",
      "open": "연중 24시간 무료 개방",
      "access": "중앙보훈병원역 9호선 급행 → 고속터미널역 24분 · 댁에서 총 50분",
      "highlights": [
        "세빛섬과 반포대교 야경 수변길",
        "잠수교 차량 통제 중(보행·자전거는 통행 가능), 분수는 동절기 미가동"
      ],
      "mapUrl": "http://place.map.kakao.com/8142957"
    },
    "indoor": {
      "name": "서울역사박물관",
      "hours": "무료 개방 (화~일)",
      "access": "370번 버스 직행 약 60분",
      "reason": "밤 비 오기 전 또는 우천 시 실내 대안"
    },
    "wrist": {
      "time": "22:30",
      "targetSteps": 8000,
      "reward": 100,
      "expiry": "당일 자정 소멸",
      "note": "오늘 8,000보를 채우면 손목닥터9988에서 100p를 받을 수 있습니다. 자정이 지나면 사라지니 밤 10시 30분 알림에 앱을 열어 수령하세요."
    },
    "note": "날씨·대기질은 2026-12-02 06:23 조회 기준(기상청 05:00 발표, Apple Weather, 에어코리아)입니다."
  },
  "schedule": {
    "date": "2026-12-02",
    "items": [
      {
        "time": "06:23",
        "title": "☀️ 아침 브리핑",
        "detail": "날씨·대기질·오늘 일정·챙길 것 브리핑",
        "today": "done",
        "todayLabel": "오늘 완료",
        "lastRun": "2026-12-02 06:23",
        "action": "☀️ 아침 브리핑"
      },
      {
        "time": "07:00",
        "title": "🪙 티스토리 블로그 자동 발행",
        "detail": "SEO 글 1건 조사·작성·공개 발행 후 성과 점검",
        "today": "done",
        "todayLabel": "오늘 완료",
        "lastRun": "2026-12-02 07:02",
        "action": "🪙 티스토리 암호화폐 블로그 자동 운영"
      },
      {
        "time": "11:30",
        "title": "🏫 어린이집 대기 현황 점검",
        "detail": "명일로·진황도로 11곳 정원·현원·대기·0세반 확인",
        "today": "done",
        "todayLabel": "오늘 완료",
        "lastRun": "2026-12-02 11:32",
        "action": "🏫 명일로 어린이집 대기 현황 점검"
      },
      {
        "time": "19:00",
        "title": "🛍️ 네이버 주문·리뷰 점검",
        "detail": "구매확정 대기 확인과 작성 가능한 리뷰 점검",
        "today": "upcoming",
        "todayLabel": "오늘 예정",
        "lastRun": "2026-12-01 19:02",
        "action": "🛍️ 네이버 주문 점검"
      },
      {
        "time": "22:30",
        "title": "🏃 손목닥터9988 포인트 알림",
        "detail": "당일 8,000보 100p 자정 소멸 전 수령 알림",
        "today": "upcoming",
        "todayLabel": "오늘 예정",
        "lastRun": "2026-12-01 22:32",
        "action": "🏃 손목닥터9988 포인트 적립 알림"
      }
    ]
  },
  "tasks": [
    {
      "id": "review-mega",
      "title": "메가MGC커피 아메리카노 리뷰 2건",
      "detail": "기한 2026-12-07 · 예상 적립 0원(결제 3,000원 미만). 2026-11-26부터 작성 여부 답을 기다리는 중입니다.",
      "status": "결정 대기",
      "tone": "amber",
      "tab": "naver",
      "due": "2026-12-07"
    },
    {
      "id": "child-register",
      "title": "아이사랑 아동 등록 + 희망 어린이집 3곳 선택",
      "detail": "마이룸 등록 아동 0명, 대기 신청 0건. 아동 등록 없이는 입소대기 신청을 넣을 수 없습니다.",
      "status": "필요",
      "tone": "red",
      "tab": "daycare",
      "due": null
    },
    {
      "id": "ga4-sc",
      "title": "GA4 ↔ Search Console 속성 연결",
      "detail": "GA4 홈에 연결 권장 카드가 계속 노출됩니다(미연결). Admin → Search Console 통합에서 약 1분이면 됩니다.",
      "status": "대기",
      "tone": "slate",
      "tab": "blog",
      "due": null
    },
    {
      "id": "adsense-review",
      "title": "AdSense 사이트 심사 결과",
      "detail": "tokenpilot.tistory.com · 2026-11-17 신청 후 15일째 'Getting ready'입니다.",
      "status": "검토 중",
      "tone": "blue",
      "tab": "blog",
      "due": null
    },
    {
      "id": "pickmind-ads",
      "title": "pickmind.kr Ads.txt 'Not found'",
      "detail": "11-24에 Authorized → Not found로 바뀌었습니다. 같은 AdSense 계정의 다른 사이트 상태도 함께 확인이 필요합니다.",
      "status": "확인",
      "tone": "amber",
      "tab": "blog",
      "due": null
    },
    {
      "id": "sc-index",
      "title": "Search Console 색인 생성 요청",
      "detail": "11-26 안내 후 실행하지 않았습니다. 다만 색인이 24 → 40건으로 늘어 우선순위는 낮아졌습니다.",
      "status": "보류 · 개선됨",
      "tone": "green",
      "tab": "blog",
      "due": null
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
      "icon": "🚶",
      "label": "반포한강공원",
      "sub": "카카오맵",
      "url": "http://place.map.kakao.com/8142957"
    }
  ],
  "footer": {
    "nextUpdates": [
      {
        "time": "19:00",
        "label": "네이버 주문·리뷰 점검"
      },
      {
        "time": "22:30",
        "label": "손목닥터9988 알림"
      }
    ],
    "note": "이 페이지는 data/dashboard.json 하나만 갱신하면 내용이 바뀌는 정적 대시보드입니다."
  }
};
