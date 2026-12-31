# TALKTALK

개인용 영어 회화·기술 미팅 연습 PWA (빌드 없는 단일 `index.html`).

- 라이브: https://qkr29151202-png.github.io/talktalk/
- 3탭: **대화**(업무·미팅 / 일상·스몰토크 / 자유 주제) · **내 카드** · **반복 표현**
- **통화 모드**: 대화 탭 상단 `통화` 버튼 → AI TTS 질문 → 자동으로 마이크 듣기(en-US) → 약 2초 침묵 시 자동 전송 → Gemini 응답·교정 카드·습관 통계 백그라운드 저장 → TTS 재생 → 다시 듣기 무한 루프. `음소거` / `일시정지` / `통화 종료`, AI가 말하는 동안 마이크 중지(하울링 방지), 화면 꺼짐 방지(Screen Wake Lock, 지원 기기만).
- **통화 모드 iOS 안정화**: 매 턴 `new SpeechRecognition()` 새 인스턴스, TTS `cancel()` 후 120ms 뒤 `speak()`, `SpeechSynthesisUtterance`는 `window._callUtterance`에 유지, TTS `onend`가 오지 않으면 단어 수 기반 폴백 타이머가 같은 경로로 다음 듣기 시작, 음성 인식 시작이 실패/무응답이면 자동 재시도 2회 후 큰 원형 **`탭해서 계속 말하기`**(마이크 다시 켜기) 버튼, 통화 화면 아래 한 줄 디버그 상태(`상태: … · 오류: …`), 인식 조각은 공백 정규화 후 `' '`로 join.
- AI: Google Gemini API (`gemini-3.5-flash-lite` 기본, `gemini-3.1-flash-lite` 선택), JSON 구조화 응답
  - `reply`, `replyKo`, `correction`, `tipKo`, `habits[]`, `saveRecommended`
- 음성: Web Speech API(음성 인식 en-US) + iOS 내장 영어 TTS(`speechSynthesis`)
- 잠금: PIN 4자리(해시만 코드에 저장), 이 기기에서 잠금 유지 옵션
- 기억: 저장 카드 최대 15개 + 반복 표현 Top 5 + 최근 대화 6턴을 매 요청 system instruction에 자동 주입

## API 키 (중요)

- API 키는 저장소·코드·문서 어디에도 없다.
- 앱 → 우측 상단 ⚙ 설정 → **Gemini API 키**에 붙여넣으면 그 기기 브라우저 `localStorage`에만 저장된다.
- 다시 붙여넣을 때는 채팅의 `pickle://vault/secret/GEMINI_ENGLISH_API_KEY` 카드에서 복사.

## 파일

- `index.html` — 앱 전체 (HTML/CSS/JS)
- `manifest.json`, `sw.js`, `robots.txt`, `icon.svg`, PNG 아이콘
- `scripts/make_icons.py` — 아이콘 생성 스크립트

## 검색 차단

`noindex, nofollow` 메타 태그 + `robots.txt`(`Disallow: /`). 공개 저장소에 개인정보·회사 기밀·키 0건.
