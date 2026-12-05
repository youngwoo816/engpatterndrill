# 서버 자동 배포 설정 (1회, 약 5분)

한 번 설정하면 `push/worker.js`가 바뀔 때마다 GitHub가 Cloudflare 워커(`rep-english`)를 **자동으로 배포**합니다.
더 이상 코드를 복사해서 붙여 넣을 필요가 없습니다.

> 토큰·ID는 **GitHub 저장소 비밀**에만 넣으세요. 채팅·코드·`config.js`에는 절대 적지 마세요.

## 1. Cloudflare API 토큰 만들기
1. Cloudflare 대시보드 오른쪽 위 **사람 아이콘 → My Profile(내 프로필) → API Tokens(API 토큰)**
2. **Create Token(토큰 생성)** → 템플릿 **Edit Cloudflare Workers** 옆 **Use template(템플릿 사용)**
3. **Account Resources**: Include → 내 계정 선택
   **Zone Resources**: Include → All zones (도메인이 없어도 그대로 두면 됨)
4. **Continue to summary → Create Token** → 나온 토큰을 **복사** (이 화면을 닫으면 다시 볼 수 없음)

## 2. 계정 ID · KV ID 확인
- **계정 ID**: 대시보드 왼쪽 메뉴 **Workers & Pages** → 오른쪽의 **Account ID** 복사
  (또는 대시보드 주소 `dash.cloudflare.com/` 바로 뒤 32자리)
- **KV ID**: 왼쪽 메뉴 **Storage & Databases → Workers KV** → `rep-english-push` 줄의 **ID** 복사 (32자리)

## 3. GitHub 저장소에 비밀 3개 등록
https://github.com/youngwoo816/engpatterndrill/settings/secrets/actions → **New repository secret**

| Name (정확히 이대로) | Secret |
|---|---|
| `CLOUDFLARE_API_TOKEN` | 1번에서 복사한 토큰 |
| `CLOUDFLARE_ACCOUNT_ID` | 계정 ID |
| `CF_KV_ID` | KV ID |

## 4. 첫 배포 실행
1. https://github.com/youngwoo816/engpatterndrill/actions/workflows/deploy-worker.yml
2. **Run workflow → Run workflow** (초록 버튼)
3. 1~2분 뒤 초록 체크 ✅ 면 완료. 빨간 ❌ 이면 실패한 단계를 열어 보면 원인이 한국어로 나옵니다.
4. 확인: https://rep-english.youngwoo816.workers.dev 에 `"version":5` 가 보이면 정상

## 유지되는 것
- 워커 비밀(`ADMIN_KEY`, `AZURE_SPEECH_KEY`, `AZURE_SPEECH_REGION`)과 대시보드에서 넣은 변수(`ALLOW_ORIGIN` 등)는 그대로 유지
- KV(`SUBS`) 연결, 5분 크론, 워커 주소(`rep-english.youngwoo816.workers.dev`)도 같음 — 배포할 때마다 같은 값으로 다시 설정됨

## 문제가 생기면
- `Authentication error`: 토큰을 다시 만들어 `CLOUDFLARE_API_TOKEN`을 덮어쓰기 (템플릿·계정 선택 확인)
- `배포 후 버전이 …이 아니에요`: 1~2분 뒤 Actions에서 다시 실행 (Cloudflare 반영 지연)
- 급할 때는 예전 방식(대시보드 Edit code에 붙여 넣기)도 그대로 쓸 수 있음
