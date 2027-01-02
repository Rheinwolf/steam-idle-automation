# 변경 기록 – SIA: Remote Control (휴대폰 앱, Android + iPhone)

> 🌍 [English](../../CHANGELOG-Mobile.md) · 한국어

휴대폰 앱은 PC 프로그램과 같은 버전 번호를 쓰며 릴리스마다 새로 빌드됩니다. 여기에 없는 버전은 앱에 변경 사항이 없습니다.

## [4.1.4] – 2027-01-02

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [4.1.3] – 2027-01-02

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [4.1.2] – 2027-01-02

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [4.1.1] – 2027-01-02

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [4.1.0] – 2027-01-02

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [4.0.9] – 2027-01-02

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [4.0.8] – 2027-01-02

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [4.0.7] – 2027-01-02

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [4.0.6] – 2027-01-02

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [4.0.5] – 2027-01-02

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [4.0.4] – 2027-01-02

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [4.0.3] – 2027-01-02

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +10 (`mobile/android-native/app/src/test`)

## [4.0.2] – 2027-01-02

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (Android), +2 (iPhone)

## [4.0.1] – 2027-01-02

### 새 기능 – 부족한 카드 구매: 시작한 세트를 완성하고 Steam 레벨에 얼마나 도움이 되는지 확인하기
- **얻는 것:** 다음 Steam 레벨에 배지가 몇 개, 돈이 대략 얼마나 필요한지, 그리고 열린 세트를 모두 합치면 XP가 얼마인지 알려 줍니다. 완성된 세트와 아직 무료로 나올 수 있는 카드는 따로 셉니다.
- **시작한 것부터 끝내기:** 이제 목록은 각 세트의 다음 배지에 부족한 것만 보여 줍니다. 세트당 22장이던 카드가 몇 장으로 줄어듭니다. 선택한 배지 레벨까지의 계산은 한 번만 탭하면 볼 수 있습니다.
- **원하는 대로 정렬:** 부족한 카드가 적은 순, 가장 저렴한 순, 가장 많이 플레이한 순, 이름순. 이제 휴대폰에서도 됩니다.
- **Tests:** +2 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [4.0.0] – 2027-01-02

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.9.9] – 2027-01-02

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +1 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.9.8] – 2027-01-02

### 수정 – 부족한 카드 구매: PC가 모든 세트의 가격을 읽음
- **어디까지 왔는지 보임:** PC와 휴대폰이 예를 들어 “507개 중 120개”라고 보여 주고, 가격이 아직 없는 이유도 알려 줍니다.
- **처음 열 개만이 아니라 전부:** 이제 휴대폰이 열려 있든 아니든 PC가 조건에 맞는 모든 세트의 가격을 조금씩 읽습니다. Steam에 충분히 천천히 물어보므로 긴 목록은 몇 시간이 걸립니다. 다시 시작하면 멈춘 곳부터 이어집니다.
- **오래된 가격도 날짜와 함께 계속 표시:** 전에는 여섯 시간이 지나면 사라지고 다시 “가격 모름”이 되었습니다. 장바구니는 여전히 오래된 가격으로 채워지지 않으며, PC가 먼저 Steam에 다시 물어봅니다.
- **Tests:** +1 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests`)

## [3.9.7] – 2027-01-02

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.9.6] – 2027-01-02

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.9.5] – 2027-01-01

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.9.4] – 2027-01-01

개별 변경 사항 없음. 이 버전에서는 데스크톱 앱만 바뀝니다.

## [3.9.3] – 2027-01-01

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.9.2] – 2027-01-01

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.9.1] – 2027-01-01

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.9.0] – 2027-01-01

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.8.9] – 2027-01-01

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.8.8] – 2027-01-01

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.8.7] – 2027-01-01

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.8.6] – 2027-01-01

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.8.5] – 2027-01-01

개별 변경 사항 없음. 이 버전에서는 데스크톱 앱만 바뀝니다.

## [3.8.4] – 2027-01-01

개별 변경 사항 없음. 이 버전에서는 데스크톱 앱만 바뀝니다.

## [3.8.3] – 2027-01-01

개별 변경 사항 없음. 이 버전에서는 데스크톱 앱만 바뀝니다.

## [3.8.2] – 2027-01-01

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.8.1] – 2027-01-01

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.8.0] – 2027-01-01

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.7.9] – 2027-01-01

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.7.8] – 2027-01-01

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.7.7] – 2026-12-31

개별 변경 사항 없음. 이 버전에서는 데스크톱 앱만 바뀝니다.

## [3.7.6] – 2026-12-31

개별 변경 사항 없음. 이 버전에서는 데스크톱 앱만 바뀝니다.

## [3.7.5] – 2026-12-31

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.7.4] – 2026-12-31

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.7.3] – 2026-12-31

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +1 (`mobile/android-native/app/src/test`)

## [3.7.2] – 2026-12-31

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +1 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests`)

## [3.7.1] – 2026-12-31

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +6 (`mobile/android-native/app/src/test`), +4 (`mobile/ios-native/SIARemoteTests`)

## [3.6.8] – 2026-12-31

### 수정 – 데스크톱 앱의 설치 프로그램만 해당
- **앱은 그대로입니다:** 이 버전은 Windows와 Linux용 설치 프로그램을 고친 것으로, 휴대폰에서 할 일은 없습니다(Android 및 iPhone).

## [3.6.7] – 2026-12-31

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.6.6] – 2026-12-30

### 새 기능 – 휴대폰에서 PC 글꼴 뽑기
- **PC의 글꼴 주사위:** 휴대폰에서 여는 PC 설정에 이제 “글꼴을 무작위로 바꾸기”도 있으며 간격과 범위를 고를 수 있습니다. 앱 자체는 휴대폰의 글꼴을 그대로 씁니다(Android와 iPhone).

## [3.6.5] – 2026-12-30

### 새 기능 – 글꼴과 언어는 PC를 따릅니다
- **PC와 같은 선택지:** 휴대폰 설정에 PC 폴더에 있는 언어와 글꼴이 표시됩니다. 앱 자체는 바뀌지 않았습니다(Android와 iPhone).

## [3.6.4] – 2026-12-30

개별 변경 사항 없음. 이 버전에서는 데스크톱 앱만 바뀝니다.

## [3.6.3] – 2026-12-30

### 새 기능 – 읽고 말할 수 있는 언어 다섯 가지 추가
- **음성 명령도:** 휴대폰의 음성 인식이 해당 언어를 지원하면 앱이 이제 인도네시아어, 베트남어, 태국어, 벵골어, 우르두어도 알아듣습니다(Android 및 iPhone).

## [3.6.2] – 2026-12-30

### 수정 – PC에서 온 목록이 맞습니다
- **프로그램과 모드:** 휴대폰은 PC가 아는 내용을 보여 주므로 “게임과 함께 쓰는 프로그램”, “창작마당 모드”의 수정 사항이 휴대폰에도 반영됩니다. 앱 자체는 바뀌지 않았습니다(Android와 iPhone).

## [3.6.1] – 2026-12-30

### 새 기능 – PC 창의 글꼴을 휴대폰에서 고르기
- **소파에서:** PC 설정의 “모양”에서 본문, 제목, 목록, 코드에 쓸 글꼴을 함께 들어 있는 60종 가운데 고릅니다. PC의 창이 바로 바뀝니다. 앱 자체는 휴대폰의 글꼴을 그대로 씁니다.

## [3.5.9] – 2026-12-30

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.5.8] – 2026-12-30

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.5.7] – 2026-12-30

### 수정 – 긴 메모도 휴대폰에 도착합니다
- **어떤 문자의 메모든:** 키릴 문자나 일본어, 이모지가 가득한 긴 메모가 많으면 Cloudflare를 거치기에는 너무 커서 페이지가 비어 있었습니다. 이제 데스크톱 앱이 더 작은 조각으로 나누어 보냅니다. 데모에서는 끝낸 게임의 상태가 이제 메모와 맞습니다(Android와 iPhone).

## [3.5.6] – 2026-12-30

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.5.5] – 2026-12-30

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.5.4] – 2026-12-30

### 수정 – Steam 클라우드와 플레이어 수가 더 믿을 만해졌습니다
- **휴대폰에서는 할 일이 없습니다:** 오류는 PC에 있었습니다. 새 데스크톱 앱에서는 “Steam 클라우드의 저장 데이터”과(와) “플레이어 수”이(가) 휴대폰에서도 완전한 목록을 보여 줍니다(Android 및 iPhone).

## [3.5.3] – 2026-12-30

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.5.2] – 2026-12-30

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.5.1] – 2026-12-30

### 수정 – “시작 옵션”의 비밀번호를 더 잘 숨깁니다
- **휴대폰에서 할 일은 없습니다:** 오류는 PC에 있었습니다. 새 데스크톱 앱에서는 “시작 옵션”에서 휴대폰에 더 많은 종류의 비밀번호를 숨기고, “내 게임의 DLC”도 창 없는 서버까지 빠짐없이 표시됩니다(Android 및 iPhone).

## [3.5.0] – 2026-12-30

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.4.9] – 2026-12-30

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.4.8] – 2026-12-30

### 수정 – “Steam 다운로드”와 “더 이상 판매되지 않음”의 PC 쪽 수정
- **휴대폰에서 할 일은 없습니다:** 오류는 PC에 있었습니다. 새 데스크톱 앱을 쓰면 휴대폰에서도 “Steam 다운로드”와 “더 이상 판매되지 않음”에 올바른 목록이 나오고, 방치가 일시 정지된 채로 남지 않습니다(Android 및 iPhone).

## [3.4.7] – 2026-12-30

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.4.6] – 2026-12-30

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.4.5] – 2026-12-30

### 수정 – “쌓아 둔 게임 더미”가 PC와 같은 숫자를 보여 줍니다
- **같은 퍼센트:** 휴대폰과 PC가 가끔 1 % 달랐고, 남은 것이 있는데도 휴대폰에 100 %가 나올 수 있었습니다. PC가 이미 읽는 중일 때 다시 읽기를 요청해도 오류가 아닙니다. 휴대폰에서도 “트로피 진열장”은 도전 과제 모드 없이 채워집니다(Android 및 iPhone).

## [3.4.4] – 2026-12-30

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.4.3] – 2026-12-30

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.4.2] – 2026-12-30

### 수정 – 무엇이 없는지 페이지가 알려 줍니다
- **“플레이 일기”와 “공간 확보”:** 라이브러리 시간이 아직 없거나 누군가 읽기를 멈췄으면, 끝없이 기다리는 대신 그렇게 표시합니다. 응답하지 않는 PC에는 얼마 뒤부터 30초마다만 묻습니다(Android 및 iPhone).

## [3.4.1] – 2026-12-30

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.4.0] – 2026-12-30

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.3.9] – 2026-12-30

### 수정 – PC 설정이 저절로 나타납니다
- **모든 PC 설정:** 페이지를 열 때 연결이 끊겨 있으면 다시 시도한다고만 하고 아무 일도 하지 않았습니다. 이제 설정이 나타날 때까지 실제로 다시 시도합니다(Android 및 iPhone).

## [3.3.8] – 2026-12-30

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.3.7] – 2026-12-30

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.3.6] – 2026-12-30

### 수정 – 데모에서도 제목이 보입니다
- **iPhone 데모:** 데모 표시가 별도의 줄로 옮겨져 페이지 제목을 가리지 않습니다.
- **세이브:** 목록에서 숫자만 다음 줄에 남지 않습니다(Android 및 iPhone).

## [3.3.5] – 2026-12-30

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.3.4] – 2026-12-30

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.3.3] – 2026-12-30

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.3.2] – 2026-12-29

### 수정 – 부족한 카드 장바구니가 제대로 움직입니다
- **체크 표시:** Steam 페이지가 열리면 그 세트의 체크가 풀리고, 이미 완성된 세트도 마찬가지입니다. 전에는 한 번 더 누르면 같은 카드가 장바구니에 다시 담길 수 있었습니다.
- **끝없는 기다림은 이제 그만:** 가격을 묻는 동안 PC에 연결할 수 없으면 몇 번 시도한 뒤 앱이 알려 줍니다.
- **iPhone:** 열리지 않은 페이지는 더 이상 연 것으로 세지 않습니다.

- **Tests:** `mobile/android-native/…/BuyTest.kt`, `mobile/android-native/…/CoreTest.kt`, `mobile/ios-native/…/CoreTests.swift`

## [3.3.1] – 2026-12-29

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** `mobile/android-native/app/src/test`, `mobile/ios-native/SIARemoteTests`

## [3.3.0] – 2026-12-29

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.2.9] – 2026-12-29

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +2 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests`)

## [3.2.8] – 2026-12-29

### 수정 – 긴 목록이 더 이상 되돌아가지 않습니다
- **Android와 iPhone의 소식:** PC가 Steam에 묻는 동안 아래로 많이 내려가 있으면 목록이 되돌아가거나 더 불러오지 않았습니다. 이제 보던 자리에 그대로 있습니다.
- **휴대폰에서 게임 숨기기:** 숨긴 게임을 건드리지 않도록 설정했다면 이제 그 게임의 카드도 바로 멈춥니다.
- **판매 중 한 시간이 넘는 휴식**은 120:00 대신 2:00:00으로 표시됩니다.

- **Tests:** `mobile/android-native/…/DemoTest.kt`, `mobile/ios-native/…/CoreTests.swift`

## [3.2.7] – 2026-12-29

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.2.6] – 2026-12-29

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests`)

## [3.2.5] – 2026-12-29

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.2.4] – 2026-12-29

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +2 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests`)

## [3.2.3] – 2026-12-29

개별 변경 사항 없음. 이 버전에서는 데스크톱 앱만 바뀝니다.

## [3.2.2] – 2026-12-29

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +1 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests`)

## [3.2.1] – 2026-12-29

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.2.0] – 2026-12-29

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.1.9] – 2026-12-29

### 수정 – 한 번의 탭으로 엉뚱한 것이 멈추지 않음
- **“중지 전에 확인”가 개별 게임에도 적용:** 목록과 게임 페이지에서는 확인 질문이 빠져 있었습니다.
- **시작은 시작:** 휴대폰에 이전 상태가 표시되어 있으면 시작을 눌렀을 때 실행 중인 게임이 멈출 수 있었습니다. 이제 버튼은 적힌 대로만 동작하며, 브라우저의 원격 페이지에서도 마찬가지입니다.
- **iPhone:** 음성 명령용 마이크를 시작할 수 없으면 다른 앱의 음악이 바로 돌아옵니다.

- **Tests:** +1 (`mobile/android-native/…/RowsTest.kt`), +1 (`tests/test_phone_parity.py`)

## [3.1.8] – 2026-12-28

개별 변경 사항 없음. 이 버전에서는 데스크톱 앱만 바뀝니다.

## [3.1.7] – 2026-12-28

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.1.6] – 2026-12-27

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +1 (`mobile/android-native/app/src/test`)

## [3.1.5] – 2026-12-27

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +1 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests`)

## [3.1.4] – 2026-12-27

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`tests/test_phone_parity.py`)

## [3.1.3] – 2026-12-27

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +8 (`mobile/ios-native/SIARemoteTests`)

## [3.1.2] – 2026-12-27

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.1.1] – 2026-12-27

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +6 (`mobile/android-native/…/VoiceTest.kt`), +3 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [3.1.0] – 2026-12-27

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +15 (`mobile/android-native/app/src/test`)

## [3.0.9] – 2026-12-27

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +1 (`CoreTest.kt`)

## [3.0.8] – 2026-12-27

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +2 (`mobile/android-native`, `mobile/ios-native`)

## [3.0.7] – 2026-12-27

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +1 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [3.0.6] – 2026-12-27

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.0.5] – 2026-12-27

개별 변경 사항 없음. 이 버전에서는 데스크톱 앱만 바뀝니다.

## [3.0.4] – 2026-12-27

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.0.3] – 2026-12-27

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +1 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [3.0.2] – 2026-12-27

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [3.0.1] – 2026-12-27

개별 변경 사항 없음. 이 버전에서는 데스크톱 앱만 바뀝니다.

## [3.0.0] – 2026-12-27

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +2 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.9.9] – 2026-12-27

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +4 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.9.8] – 2026-12-27

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +5 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.9.7] – 2026-12-27

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +2 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests/ChatTests.swift`)

## [2.9.6] – 2026-12-27

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +1 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.9.5] – 2026-12-26

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +5 (`mobile/android-native/app/src/test`), +4 (`mobile/ios-native/SIARemoteTests/ChatTests.swift`)

## [2.9.4] – 2026-12-26

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [2.9.3] – 2026-12-26

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +2 (`mobile/android-native/app/src/test`)

## [2.9.2] – 2026-12-26

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.9.1] – 2026-12-26

개별 변경 사항 없음. 이 버전에서는 데스크톱 앱만 바뀝니다.

## [2.9.0] – 2026-12-26

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +9 (`mobile/android-native/app/src/test`)

## [2.8.9] – 2026-12-26

개별 변경 사항 없음. 이 버전에서는 데스크톱 앱만 바뀝니다.

## [2.8.8] – 2026-12-26

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +2 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.8.7] – 2026-12-26

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +2 (`mobile/android-native/app/src/test`)

## [2.8.6] – 2026-12-26

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +1 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.8.5] – 2026-12-26

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.8.4] – 2026-12-26

개별 변경 사항 없음. 이 버전에서는 데스크톱 앱만 바뀝니다.

## [2.8.3] – 2026-12-26

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +1 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.8.2] – 2026-12-26

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +2 (`mobile/android-native/app/src/test`)

## [2.8.1] – 2026-12-26

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [2.8.0] – 2026-12-26

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [2.7.9] – 2026-12-26

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [2.7.8] – 2026-12-26

개별 변경 사항 없음. 이 버전에서는 데스크톱 앱만 바뀝니다.

## [2.7.7] – 2026-12-26

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +1 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.7.6] – 2026-12-26

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`CoreTest.kt`, `CoreTests.swift`)

## [2.7.5] – 2026-12-26

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +10 (`mobile/android-native/app/src/test`), +2 (`mobile/android-native/tour`)

## [2.7.4] – 2026-12-26

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +3 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.7.3] – 2026-12-26

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.7.2] – 2026-12-26

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/android-native/app/src/test`), +2 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.6.6] – 2026-12-25

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +2 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.6.4] – 2026-12-25

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [2.6.3] – 2026-12-25

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.6.0] – 2026-12-25

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [2.5.8] – 2026-12-25

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +15 (`mobile/android-native/app/src/test`), +13 (`mobile/ios-native/SIARemoteTests`)

## [2.5.7] – 2026-12-25

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +4 (`mobile/android-native/app/src/test`), +3 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.5.4] – 2026-12-25

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [2.5.2] – 2026-12-25

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +7 (`mobile/android-native/app/src/test`), +1 (`mobile/android-native/tour`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.5.1] – 2026-12-25

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +1 (`mobile/android-native/app/src/test`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.5.0] – 2026-12-25

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +28 (`mobile/android-native/app/src/test`), +1 (`mobile/android-native/tour`)

## [2.4.9] – 2026-12-25

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.4.8] – 2026-12-25

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +5 (`mobile/test/log_terminal_test.dart`), +2 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.4.1] – 2026-12-24

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +2 (`mobile/test/remote_app_test.dart`), +2 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.3.7] – 2026-12-24

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +7 (`mobile/test/live_test.dart`), +1 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.3.5] – 2026-12-24

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [2.3.3] – 2026-12-24

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +4 (`mobile/test/ping_history_test.dart`), +3 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.3.2] – 2026-12-24

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +7 (`mobile/test/shared_test.dart`)

## [2.2.7] – 2026-12-24

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [2.2.6] – 2026-12-24

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +5 (`mobile/test/ping_changelog_test.dart`), +6 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.2.4] – 2026-12-24

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/test/overview_test.dart`), +2 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.0.7] – 2026-12-23

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

## [2.0.6] – 2026-12-23

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +4 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [2.0.5] – 2026-12-23

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **Tests:** +3 (`mobile/test/detail_page_test.dart`), +4 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [1.8.8] – 2026-12-23

개별 변경 사항 없음 – [공통 변경 기록](CHANGELOG.md)을 참고하세요.

- **테스트:** +6 (`mobile/test/push_section_test.dart`, `mobile/test/live_pc_test.dart`, `mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [1.4.2] – 2026-12-21

### 추가 – Liquid Glass를 지원하는 네이티브 iPhone 앱
- **같은 기능을 네이티브로 새로 구현:** 개요, 검색과 필터가 있는 목록, 로그, 시작/중지, 동시 실행 게임 수, QR 코드 또는 직접 입력으로 페어링, 인증서 고정, 일회용 코드, 백그라운드 알림, 오프라인 경보 — 이전과 같은 API입니다.
- **Liquid Glass (iOS 26):** 카드, 필터, 버튼, 메시지가 터치에 반응하고 서로 녹아드는 진짜 유리이며, 배경은 움직이는 오로라(또는 실행 중인 게임 표지, 고정 그라데이션, 단색)입니다. iOS 17–18: 반투명 유리.
- *설정 → 디자인*에 **새 설정 26개**(스타일, 일반/투명 유리, 상태 색조, 강조 색상, 배경, 다크/라이트, 진동)와 *고급*(모서리 반경, 간격, 합쳐짐, 탭 막대, 상태 막대, 게임 표지, 링 또는 막대, 새로 고침 간격, 로그 줄 수와 크기, 중지 전 확인, 초기화), 그리고 어떤 이벤트를 알릴지 선택. 권장 값만 표시되며 강제되는 것은 없습니다.
- 라이트, 다크, 색조와 iOS 26 투명/색조 유리 모양용 **앱 아이콘**.
- **테스트:** +12 (`mobile/ios-native/SIARemoteTests/CoreTests.swift`)

## [1.2.2] – 2026-12-20

### 추가 – 시작 화면, 숨긴 PC, 일회용 코드
- **앱 설정**(톱니바퀴): 시작 화면을 고르세요 – 자동(PC가 하나만 표시되면 바로 그 PC), 항상 목록, 마지막으로 사용한 PC 또는 특정 PC. 목록에서 PC를 숨길 수도 있습니다(페어링과 알림은 유지).
- **일회용 코드**와 **새 주소의 PC 찾기** – [공통 변경 기록](CHANGELOG.md)을 참고하세요. iPhone에서는 Apple의 멀티캐스트 권한이 필요한데 사이드로드한 앱은 받을 수 없으니 새 주소를 입력하세요.
- **테스트:** +3(`app_prefs_test.dart`), 테스트 PC로 +2(`live_pc_test.dart`), 총 30개.

## [0.9.1] – 2026-12-19

### 추가 – PC가 오프라인이 되면 알림
- **오프라인 알림:** 알림을 켜 두면, 전에 응답하던 PC가 15~240분 동안 연결되지 않을 때(정전, 충돌, 업데이트 재시작)도 장애마다 한 번 알려 주고, 다시 연결되면 알려 줍니다. *원격* 페이지에서 PC별 설정(켬, 30분). Android는 약 15분마다, iOS는 시스템이 앱 실행을 허용할 때 확인합니다.
- **테스트:** 새 테스트 4개(`offline_alarm_test.dart`), 총 25개.

## [0.8.4] – 2026-12-19

### 보안 – iPhone 네트워크 보호
- **iPhone:** 앱이 더 이상 모든 주소에 대해 Apple의 네트워크 보호(App Transport Security)를 끄지 않습니다. 앱에 필요한 홈 네트워크만 허용되며, PC 연결은 계속 지문으로 확인됩니다.

## [0.7.7] – 2026-12-19

### 보안 – 암호화된 연결
- **PC 지문 확인:** 0.7.7 이상의 PC와는 HTTPS로 통신하고 QR 코드의 인증서만 받아들입니다. 이전 PC는 암호화 없이 계속 사용할 수 있습니다.
- **스캔 없이 새 PC 인증서:** PC가 새 인증서를 만들면 앱이 PC의 증명을 확인하고 백그라운드에서도 스스로 넘겨받습니다. 증명이 틀리면 멈추고 다시 스캔하라고 요청합니다.
- **입력으로 페어링:** 앱이 PC 화면과 비교할 수 있도록 PC 지문을 보여 줍니다. 연결이 암호화되면 개요에 🔒가 표시됩니다.
- **테스트:** 새 테스트 3개(2개는 실제 암호화 Python 서버 대상), 총 21개.

## [0.6.5] – 2026-12-19

### 추가 – Android 및 iPhone용 휴대폰 앱
- **두 휴대폰을 위한 하나의 앱:** Flutter로 작성(`mobile/`)되어 Android와 iPhone이 항상 같은 기능과 같은 버전을 갖습니다. Flutter 데스크톱 프로그램의 코드(페어링 코드 규칙, API 버전, 검색 규칙)를 재사용합니다.
- **페어링:** *설정 → 휴대폰 리모컨*의 QR 코드를 스캔하거나 링크 / 주소와 코드를 입력하세요. 여러 PC를 지원하며 주소, 포트, 코드는 휴대폰 금고(Android Keystore / iPhone 키체인)에 보관됩니다.
- **웹 리모컨이 하는 모든 것:** 진행률과 남은 시간 개요, 플레이 시간·도전 과제(확인 필요)·무료 패키지 시작/중지, 라이브러리 다시 불러오기, 필터와 검색이 있는 목록(PC 표와 같은 규칙: `>20`, `!demo`, `a | b`, `5..10`), 탭 한 번으로 개별 게임 시작/중지, 동시 게임 수, 로그. 버튼은 PC가 제공하는 기능에만 나타납니다.
- **알림:** 백그라운드에서 약 15분마다 각 PC를 확인하고 완료되거나 중지된 실행, 목표에 도달한 게임, 새 무료 패키지를 알려 줍니다.
- **17개 언어**, PC 프로그램과 같은 어두운 Steam 디자인.
- **모든 릴리스의 다운로드:** `…-Android.apk`(프로젝트 키로 서명, 업데이트는 덮어쓰기 설치)와 `…-iOS-unsigned.ipa`(Sideloadly와 Apple ID로 설치).
- **테스트:** 18개 테스트, 그중 3개는 실제 Python 리모컨 서버(`mobile/tool/fake_pc.py`) 대상; 명령에서 빠진 `Content-Length`를 찾아 고쳤습니다.
