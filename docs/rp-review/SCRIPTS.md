# 롤플레이 전체 대본 (검수용, 자동 생성)

> 이 파일은 `tools/rp_export.py`가 만든 읽기용 문서입니다. **수정은 `data/rp-src/<카테고리>.txt`에서** 하세요.

## 일상 대화 (`data/rp-src/daily.txt`)

### 주말 약속 잡기 — `daily-weekend`

- 상황: 친구와 이번 주말에 만날 약속을 잡아 보세요.
- 역할: 나 = 나 / 상대 = 친구 민
- 미션: 함께 할 일 제안하기 → 시간 정하기 → 기대감 표현하기
- 패턴: `How about ~ing?` · `Why don't we ~?` · `I can't wait to ~`

- *(장면)* 금요일 저녁, 친구 민에게서 전화가 왔어요.
- **친구 민:** Hey! Are you free this weekend?  
  ↳ 안녕! 이번 주말에 시간 돼?
- **나 (나)** — 지시: 응, 토요일에 영화 보러 가는 거 어떠냐고 제안하세요.  `미션: 함께 할 일 제안하기`  `패턴: How about ~ing?`
  - 모범답: Yeah! How about going to a movie on Saturday?
  - 모범답: How about watching a movie on Saturday?
  - 필수표현(정규식): `movie|film|cinema` / `how about|what about|why don't|let's`
  - 못 알아들었을 때: So what do you want to do? ↳ 그래서 뭐 하고 싶어?
- **[갈림길 A]**
  - **친구 민:** Sounds good, but I'm busy until three.  
    ↳ 좋아, 근데 나 3시까지 바빠.
  - **나 (나)** — 지시: 그럼 5시에 만나는 게 어떠냐고 제안하세요.  `미션: 시간 정하기`  `패턴: Why don't we ~?`
    - 모범답: Then why don't we meet at five?
    - 모범답: How about meeting at five, then?
    - 필수표현(정규식): `five|5|six|6|seven|7|four|4` / `meet|see|how about|why don't|let's`
    - 못 알아들었을 때: What time works for you? ↳ 몇 시가 좋아?
- **[갈림길 B]**
  - **친구 민:** Saturday's tough for me. I have a family dinner.  
    ↳ 토요일은 좀 어려워. 가족 저녁 식사가 있어.
  - **나 (나)** — 지시: 그럼 일요일 오후 2시는 어떠냐고 물어보세요.  `미션: 시간 정하기`  `패턴: How about ~?`
    - 모범답: How about Sunday at two, then?
    - 모범답: Why don't we meet on Sunday afternoon at two?
    - 필수표현(정규식): `sunday` / `two|2|three|3|afternoon|noon|one|1`
    - 못 알아들었을 때: When are you free, then? ↳ 그럼 언제 시간 돼?
- **친구 민:** Perfect. I'll book the tickets.  
  ↳ 좋아. 내가 표 예매할게.
- **나 (나)** — 지시: 고맙다고 하고, 빨리 보고 싶다고 말하세요.  `미션: 기대감 표현하기`  `패턴: I can't wait to ~`
  - 모범답: Thanks! I can't wait to see it.
  - 모범답: Great, thanks. I can't wait to see you.
  - 필수표현(정규식): `wait|excited|looking forward` / `see|watch|movie|it|you`
  - 못 알아들었을 때: So, are you excited? ↳ 그래서, 기대돼?
- **친구 민:** Me too. See you then!  
  ↳ 나도. 그때 봐!

### 약속에 늦을 때 — `daily-late`

- 상황: 친구와의 약속에 늦게 생겼어요. 미리 연락해서 사과하고 상황을 설명하세요.
- 역할: 나 = 나 / 상대 = 친구 지나
- 미션: 늦는다고 알리기 → 이유 설명하기 → 대안 제안하기
- 패턴: `I'm running late` · `I was going to ~` · `Why don't you ~?`

- *(장면)* 약속 시간 10분 전, 버스가 오지 않아요. 친구에게 전화를 겁니다.
- **친구 지나:** Hi! I'm already here. Where are you?  
  ↳ 안녕! 나 벌써 도착했어. 어디야?
- **나 (나)** — 지시: 미안하다고 하고, 좀 늦을 것 같다고 말하세요.  `미션: 늦는다고 알리기`  `패턴: I'm running late`
  - 모범답: Sorry, I'm running late.
  - 모범답: I'm so sorry, I'm going to be late.
  - 필수표현(정규식): `late|delayed|behind` / `sorry|i'm|i am`
  - 못 알아들었을 때: Wait, are you coming? ↳ 잠깐, 오고 있는 거야?
- **친구 지나:** Oh no. What happened?  
  ↳ 저런. 무슨 일이야?
- **나 (나)** — 지시: 버스를 타려고 했는데 버스가 안 온다고 설명하세요.  `미션: 이유 설명하기`  `패턴: I was going to ~`
  - 모범답: I was going to take the bus, but it never came.
  - 모범답: I was going to catch the bus, but it still hasn't shown up.
  - 필수표현(정규식): `bus` / `going to|was gonna|didn't come|never came|hasn't come|isn't coming|not coming|missed|late|delayed`
  - 못 알아들었을 때: Did something happen on the way? ↳ 오는 길에 무슨 일 있었어?
- **[갈림길 A]**
  - **친구 지나:** How long will it take you?  
    ↳ 얼마나 걸릴 것 같아?
  - **나 (나)** — 지시: 20분쯤 걸리니 먼저 커피를 주문하라고 하세요.  `미션: 대안 제안하기`  `패턴: Why don't you ~?`
    - 모범답: About twenty minutes. Why don't you order a coffee first?
    - 모범답: Why don't you go ahead and order? I'll be there in twenty minutes.
    - 필수표현(정규식): `coffee|order|drink|inside|start|first` / `why don't you|you can|go ahead|please|you could|maybe`
    - 못 알아들었을 때: So what should I do while I wait? ↳ 그럼 기다리는 동안 뭐 하지?
- **[갈림길 B]**
  - **친구 지나:** It's really cold out here.  
    ↳ 여기 밖이 너무 추워.
  - **나 (나)** — 지시: 카페 안에 들어가서 기다리라고 하세요.  `미션: 대안 제안하기`  `패턴: Why don't you ~?`
    - 모범답: Why don't you wait inside the café?
    - 모범답: Why don't you go into the coffee shop and wait?
    - 필수표현(정규식): `inside|in the|cafe|café|coffee shop|go in|warm` / `why don't you|you should|go|please|maybe`
    - 못 알아들었을 때: So where should I wait? ↳ 그럼 어디서 기다릴까?
- **친구 지나:** Okay, no problem. See you soon!  
  ↳ 응, 괜찮아. 이따 봐!

### 이웃에게 소음 부탁하기 — `daily-neighbor`

- 상황: 밤늦게 윗집 음악 소리가 너무 커요. 정중하게 줄여 달라고 부탁하세요.
- 역할: 나 = 아랫집 주민 / 상대 = 윗집 이웃
- 미션: 정중하게 말 꺼내기 → 문제 설명하기 → 부탁하기
- 패턴: `Sorry to bother you, but ~` · `It's a little ~` · `Could you ~ a little?`

- *(장면)* 밤 11시, 윗집 문을 두드립니다.
- **윗집 이웃:** Oh, hi. Can I help you?  
  ↳ 아, 안녕하세요. 무슨 일이세요?
- **나 (아랫집 주민)** — 지시: 방해해서 미안하다고 하고, 아랫집에 산다고 말하세요.  `미션: 정중하게 말 꺼내기`  `패턴: Sorry to bother you, but ~`
  - 모범답: Sorry to bother you, but I live downstairs.
  - 모범답: Hi, sorry to bother you. I'm your neighbor from downstairs.
  - 필수표현(정규식): `sorry|excuse me` / `downstairs|below|live|neighbor|neighbour`
  - 못 알아들었을 때: Sorry, who are you? ↳ 죄송한데 누구세요?
- **윗집 이웃:** Oh, nice to meet you. Is something wrong?  
  ↳ 아, 반가워요. 무슨 문제 있으세요?
- **나 (아랫집 주민)** — 지시: 음악 소리가 좀 커서 잠을 못 자겠다고 설명하세요.  `미션: 문제 설명하기`  `패턴: It's a little ~`
  - 모범답: The music is a little loud, and I can't sleep.
  - 모범답: It's a bit loud, and I can't fall asleep.
  - 필수표현(정규식): `music|noise|sound|loud` / `sleep|loud|hear`
  - 못 알아들었을 때: Is there a problem? ↳ 문제가 있나요?
- **[갈림길 A]**
  - **윗집 이웃:** Oh, I'm so sorry! I didn't realize.  
    ↳ 어머, 정말 죄송해요! 몰랐어요.
  - **나 (아랫집 주민)** — 지시: 소리를 조금만 줄여 줄 수 있는지 부탁하세요.  `미션: 부탁하기`  `패턴: Could you ~ a little?`
    - 모범답: Could you turn it down a little?
    - 모범답: Could you keep it down a little, please?
    - 필수표현(정규식): `turn|keep|lower|quiet` / `down|quiet|lower|little`
    - 못 알아들었을 때: So, what would you like me to do? ↳ 그럼 어떻게 해 드릴까요?
- **[갈림길 B]**
  - **윗집 이웃:** We're having a small party. It'll end soon.  
    ↳ 작은 파티 중이에요. 곧 끝나요.
  - **나 (아랫집 주민)** — 지시: 몇 시에 끝나는지 묻고, 그 전까지 조금만 줄여 달라고 하세요.  `미션: 부탁하기`  `패턴: Could you ~ a little?`
    - 모범답: What time will the party end? Could you turn it down a little until then?
    - 모범답: What time will it end? Could you keep it down a little?
    - 필수표현(정규식): `turn|keep|lower|quiet` / `down|quiet|lower|little`
    - 못 알아들었을 때: What would you like me to do? ↳ 어떻게 해 드릴까요?
- **윗집 이웃:** Of course. Sorry again, and good night!  
  ↳ 물론이죠. 다시 한번 죄송해요. 안녕히 주무세요!

### 집들이 초대받기 — `daily-housewarming`

- 상황: 친구가 새집으로 초대했어요. 초대에 답하고, 도울 일을 제안하세요.
- 역할: 나 = 나 / 상대 = 친구 수진
- 미션: 초대에 응하기 → 도움 제안하기 → 고마움 표현하기
- 패턴: `I'd love to ~` · `Do you want me to ~?` · `Thanks for ~ing`

- *(장면)* 친구 수진이 메시지를 보냈어요.
- **친구 수진:** I just moved into my new place! Would you like to come over on Friday?  
  ↳ 나 새집으로 이사했어! 금요일에 놀러 올래?
- **나 (나)** — 지시: 좋다고, 꼭 가고 싶다고 말하세요.  `미션: 초대에 응하기`  `패턴: I'd love to ~`
  - 모범답: I'd love to come!
  - 모범답: Of course, I'd love to come over.
  - 필수표현(정규식): `love to|i'd like to|of course|sure|definitely|yes|count me in` / `come|go|be there|visit`
  - 못 알아들었을 때: So, can you come? ↳ 그래서, 올 수 있어?
- **친구 수진:** Great! It's at seven.  
  ↳ 잘됐다! 7시야.
- **나 (나)** — 지시: 뭐 좀 가져갈지 물어보세요.  `미션: 도움 제안하기`  `패턴: Do you want me to ~?`
  - 모범답: Do you want me to bring anything?
  - 모범답: Should I bring some drinks or snacks?
  - 필수표현(정규식): `bring|get|buy|take` / `want me|should i|can i|shall i|need`
  - 못 알아들었을 때: Is there anything you'd like to ask? ↳ 물어볼 거 있어?
- **[갈림길 A]**
  - **친구 수진:** Maybe some dessert?  
    ↳ 디저트 좀 가져올래?
  - **나 (나)** — 지시: 좋다고, 케이크를 가져가겠다고 하세요.  `패턴: I'll ~`
    - 모범답: Sure, I'll bring a cake.
    - 모범답: No problem. I'll bring a cake.
    - 필수표현(정규식): `cake|dessert|pie|cookies|ice cream` / `i'll|i will|bring|get|sure`
    - 못 알아들었을 때: What will you bring? ↳ 뭐 가져올 거야?
- **[갈림길 B]**
  - **친구 수진:** No need. Just bring yourself!  
    ↳ 필요 없어. 몸만 와!
  - **나 (나)** — 지시: 알겠다고 하고, 주소를 문자로 보내 달라고 하세요.  `패턴: Could you ~?`
    - 모범답: Okay! Could you text me the address?
    - 모범답: Got it. Can you send me the address?
    - 필수표현(정규식): `address|location` / `text|send|message`
    - 못 알아들었을 때: Do you need anything else? ↳ 더 필요한 거 있어?
- **친구 수진:** See you on Friday!  
  ↳ 금요일에 봐!
- **나 (나)** — 지시: 초대해 줘서 고맙다고 말하세요.  `미션: 고마움 표현하기`  `패턴: Thanks for ~ing`
  - 모범답: Thanks for inviting me!
  - 모범답: Thanks for asking me to come over!
  - 필수표현(정규식): `thank|thanks` / `invit|asking|having`
  - 못 알아들었을 때: Anything else? ↳ 또 할 말 있어?

### 잃어버린 물건 찾기 — `daily-lost`

- 상황: 카페에서 휴대폰이 안 보여요. 친구에게 도움을 요청하세요.
- 역할: 나 = 나 / 상대 = 친구 태오
- 미션: 문제 알리기 → 도움 요청하기 → 마지막 기억 말하기
- 패턴: `I can't find my ~` · `Can you help me ~?` · `I think I ~`

- *(장면)* 카페에서 나가려는데 주머니가 비어 있어요.
- **친구 태오:** Ready to go?  
  ↳ 갈 준비 됐어?
- **나 (나)** — 지시: 잠깐만, 휴대폰을 못 찾겠다고 말하세요.  `미션: 문제 알리기`  `패턴: I can't find my ~`
  - 모범답: Wait, I can't find my phone.
  - 모범답: Hold on. I can't find my phone anywhere.
  - 필수표현(정규식): `phone|cell|mobile` / `can't find|cannot find|lost|missing|where is|don't know where`
  - 못 알아들었을 때: What's wrong? ↳ 왜 그래?
- **친구 태오:** Oh no. Are you sure?  
  ↳ 저런. 확실해?
- **나 (나)** — 지시: 찾는 것 좀 도와 달라고 부탁하세요.  `미션: 도움 요청하기`  `패턴: Can you help me ~?`
  - 모범답: Can you help me find it?
  - 모범답: Could you help me look for it?
  - 필수표현(정규식): `help` / `find|look|search`
  - 못 알아들었을 때: What do you want me to do? ↳ 내가 뭘 해 줄까?
- **[갈림길 A]**
  - **친구 태오:** Sure. When did you last use it?  
    ↳ 그럼. 마지막으로 언제 썼어?
  - **나 (나)** — 지시: 계산할 때 테이블에 둔 것 같다고 말하세요.  `미션: 마지막 기억 말하기`  `패턴: I think I ~`
    - 모범답: I think I left it on the table when I paid.
    - 모범답: I think I put it on the table when I paid.
    - 필수표현(정규식): `think|maybe|probably` / `table|counter|pay|paid|left|put`
    - 못 알아들었을 때: Do you remember where you put it? ↳ 어디 뒀는지 기억나?
- **[갈림길 B]**
  - **친구 태오:** Let me call it. ... I hear it ringing!  
    ↳ 내가 전화해 볼게. … 벨 소리 들린다!
  - **나 (나)** — 지시: 화장실에 두고 온 것 같다고 말하세요.  `미션: 마지막 기억 말하기`  `패턴: I think I ~`
    - 모범답: I think I left it in the restroom.
    - 모범답: I think I left my phone in the bathroom.
    - 필수표현(정규식): `think|maybe|probably|must` / `bathroom|restroom|toilet|left|put`
    - 못 알아들었을 때: Where do you think it is? ↳ 어디 있는 것 같아?
- **친구 태오:** Found it! Here you go.  
  ↳ 찾았다! 여기 있어.

## 여행 영어 (`data/rp-src/travel.txt`)

### 호텔 방 문제 해결 — `travel-hotel`

- 상황: 체크인 후 방에 문제가 생겼어요. 프런트 직원에게 문제를 설명하고 해결해 달라고 요청하세요.
- 역할: 나 = 투숙객 / 상대 = 호텔 직원
- 미션: 예약 확인하기 → 방 문제 설명하기 → 해결 방법 요청하기
- 패턴: `I have a reservation ~` · `Is ~ included?` · `Sorry, but there's a problem with ~` · `Could I ~?` · `Is there any way ~?`

- *(장면)* 호텔 프런트에 도착했어요.
- **호텔 직원:** Good evening! Welcome to the Grand Hotel. How can I help you?  
  ↳ 안녕하세요! 그랜드 호텔에 오신 걸 환영해요. 무엇을 도와드릴까요?
- **나 (투숙객)** — 지시: 김민지 이름으로 예약했다고 말하세요.  `미션: 예약 확인하기`  `패턴: I have a reservation ~`
  - 모범답: Hi, I have a reservation under Kim.
  - 모범답: I have a reservation under Minji Kim.
  - 필수표현(정규식): `reservation|booking|booked|reserved`
  - 못 알아들었을 때: Do you have a reservation with us? ↳ 저희 호텔에 예약하셨나요?
  - 못 알아들었을 때: Under what name is the reservation? ↳ 어떤 이름으로 예약하셨어요?
- **호텔 직원:** Let me check... Yes, a double room for two nights. Here's your key. You're in room 805.  
  ↳ 확인해 볼게요… 네, 더블룸 2박이시네요. 열쇠 여기 있어요. 805호예요.
- **나 (투숙객)** — 지시: 고맙다고 하고, 조식이 포함인지 물어보세요.  `패턴: Is ~ included?`
  - 모범답: Thank you. Is breakfast included?
  - 모범답: Thanks. Is breakfast included in the price?
  - 필수표현(정규식): `breakfast` / `includ`
  - 못 알아들었을 때: Is there anything you'd like to know about your stay? ↳ 숙박 관련해서 궁금한 게 있으세요?
  - 못 알아들었을 때: Do you have any questions about the room? ↳ 방에 대해 궁금한 점 있으세요?
- **호텔 직원:** Yes, it is. Breakfast is served from seven to ten on the second floor.  
  ↳ 네, 포함이에요. 조식은 2층에서 7시부터 10시까지예요.
- *(장면)* 방에 들어가 보니 에어컨이 작동하지 않아요. 다시 프런트로 갑니다.
- **호텔 직원:** Hello again. Is everything all right with your room?  
  ↳ 다시 오셨네요. 방은 괜찮으세요?
- **나 (투숙객)** — 지시: 죄송하지만 방에 문제가 있다고, 에어컨이 작동하지 않는다고 말하세요.  `미션: 방 문제 설명하기`  `패턴: Sorry, but there's a problem with ~`
  - 모범답: Sorry, but there's a problem with my room. The air conditioner isn't working.
  - 모범답: The AC in my room isn't working.
  - 필수표현(정규식): `air ?con|\bac\b|a/c|air-con|cooling|cooler` / `not|n't|broken|doesn|stopped`
  - 못 알아들었을 때: Oh, is something wrong with your room? ↳ 아, 방에 무슨 문제가 있나요?
  - 못 알아들었을 때: What seems to be the problem? ↳ 어떤 문제가 있으세요?
- **[갈림길 A]**
  - **호텔 직원:** I'm so sorry. I can send someone to fix it, but it might take about an hour.  
    ↳ 정말 죄송해요. 수리할 사람을 보낼 수 있는데 한 시간쯤 걸릴 수 있어요.
  - **나 (투숙객)** — 지시: 그렇게 오래 기다릴 수 없으니, 다른 방으로 바꿀 수 있는지 물어보세요.  `미션: 해결 방법 요청하기`  `패턴: Could I ~?`
    - 모범답: I can't wait that long. Could I change to a different room?
    - 모범답: Could I move to another room?
    - 필수표현(정규식): `change|switch|move|another|different|new` / `room`
    - 못 알아들었을 때: What would you like me to do? ↳ 어떻게 해 드릴까요?
    - 못 알아들었을 때: Would you prefer something else? ↳ 다른 방법을 원하세요?
  - **호텔 직원:** Of course. I can move you to room 1203. It has a nice city view.  
    ↳ 물론이죠. 1203호로 옮겨 드릴게요. 시내 전망이 좋아요.
  - **나 (투숙객)** — 지시: 고맙다고 하고, 짐 옮기는 걸 도와줄 수 있는지 물어보세요.  `패턴: Could you ~?`
    - 모범답: Thank you! Could you help me with my luggage?
    - 모범답: Great, thanks. Could someone help me with my bags?
    - 필수표현(정규식): `bag|luggage|suitcase|things`
    - 못 알아들었을 때: Is there anything else I can help you with? ↳ 더 도와드릴 게 있을까요?
  - **호텔 직원:** Sure, someone will be up in a few minutes. Enjoy your stay!  
    ↳ 그럼요, 몇 분 안에 올라갈 거예요. 즐거운 시간 되세요!
- **[갈림길 B]**
  - **호텔 직원:** I'm sorry about that. Unfortunately, we're fully booked tonight, so I can't give you another room.  
    ↳ 죄송해요. 안타깝게도 오늘 밤은 만실이라 다른 방을 드릴 수가 없어요.
  - **나 (투숙객)** — 지시: 혹시 다른 방법이 있는지 물어보세요.  `미션: 해결 방법 요청하기`  `패턴: Is there any way ~?`
    - 모범답: Is there any way you could help me out?
    - 모범답: Is there anything else you can do?
    - 필수표현(정규식): `any ?way|anything|other option|something|what (else )?can`
    - 못 알아들었을 때: I'm sorry. What would you like me to do? ↳ 죄송해요. 어떻게 해 드리면 될까요?
  - **호텔 직원:** Let me see... I can bring you a fan right now and give you a free breakfast tomorrow. Would that be okay?  
    ↳ 음… 지금 선풍기를 갖다드리고 내일 조식을 무료로 드릴게요. 괜찮으시겠어요?
  - **나 (투숙객)** — 지시: 그거면 괜찮다고 하고, 고맙다고 말하세요.  `패턴: That works`
    - 모범답: That's fine. Thank you so much.
    - 모범답: That works for me. Thanks a lot.
    - 필수표현(정규식): `okay|ok|fine|great|good|works|sounds|perfect|sure`
    - 못 알아들었을 때: So, would that be okay with you? ↳ 그럼 괜찮으시겠어요?
  - **호텔 직원:** You're welcome. I'll send the fan up right away. Have a good night!  
    ↳ 별말씀을요. 선풍기 바로 올려 보낼게요. 좋은 밤 되세요!

### 공항 체크인과 좌석 변경 — `travel-checkin`

- 상황: 공항 카운터에서 체크인하고, 원하는 좌석으로 바꿔 달라고 요청하세요.
- 역할: 나 = 승객 / 상대 = 항공사 직원
- 미션: 체크인하기 → 좌석 요청하기 → 수하물 확인하기
- 패턴: `I'd like to ~` · `Could I get ~?` · `Do I need to ~?`

- *(장면)* 인천공항 출국 카운터 앞이에요.
- **항공사 직원:** Good morning. Where are you flying today?  
  ↳ 안녕하세요. 오늘 어디로 가세요?
- **나 (승객)** — 지시: 런던행 비행기 체크인하고 싶다고 말하세요.  `미션: 체크인하기`  `패턴: I'd like to ~`
  - 모범답: I'd like to check in for my flight to London.
  - 모범답: Hi, I'd like to check in, please. I'm flying to London.
  - 필수표현(정규식): `check ?in|checking in` / `london|flight`
  - 못 알아들었을 때: Are you checking in today? ↳ 오늘 체크인하시나요?
  - 못 알아들었을 때: Where are you headed? ↳ 어디로 가세요?
- **항공사 직원:** May I see your passport, please? ... Thank you. You have a middle seat.  
  ↳ 여권 보여 주시겠어요? … 감사합니다. 가운데 좌석이네요.
- **나 (승객)** — 지시: 통로 쪽 좌석으로 받을 수 있는지 물어보세요.  `미션: 좌석 요청하기`  `패턴: Could I get ~?`
  - 모범답: Could I get an aisle seat, please?
  - 모범답: Is it possible to get an aisle seat?
  - 필수표현(정규식): `aisle|window` / `seat|could|can|possible`
  - 못 알아들었을 때: Is there anything you'd like to change? ↳ 바꾸고 싶은 게 있으세요?
- **[갈림길 A]**
  - **항공사 직원:** Sure, I can give you 32C. That's an aisle seat.  
    ↳ 네, 32C로 드릴게요. 통로 쪽이에요.
  - **나 (승객)** — 지시: 고맙다고 하고, 가방 두 개를 부쳐야 한다고 말하세요.  `미션: 수하물 확인하기`  `패턴: I need to ~`
    - 모범답: Thank you. I need to check two bags.
    - 모범답: Great. I have two bags to check.
    - 필수표현(정규식): `bag|luggage|suitcase` / `two|2|check|need`
    - 못 알아들었을 때: Do you have any bags to check? ↳ 부치실 짐 있으세요?
- **[갈림길 B]**
  - **항공사 직원:** I'm sorry, all the aisle seats are taken.  
    ↳ 죄송해요, 통로 쪽 좌석이 다 찼어요.
  - **나 (승객)** — 지시: 그럼 창가 좌석은 있는지 묻고, 가방 하나를 부친다고 말하세요.  `미션: 수하물 확인하기`  `패턴: Is there ~?`
    - 모범답: Is there a window seat, then? I have one bag to check.
    - 모범답: Then could I get a window seat? And I'd like to check one bag.
    - 필수표현(정규식): `window` / `bag|luggage|suitcase|check`
    - 못 알아들었을 때: Do you have any bags to check? ↳ 부치실 짐 있으세요?
- **항공사 직원:** Okay. Please put your bags on the scale.  
  ↳ 네. 가방을 저울 위에 올려 주세요.
- **나 (승객)** — 지시: 기내에 노트북을 들고 타도 되는지 물어보세요.  `패턴: Do I need to ~?`
  - 모범답: Can I take my laptop on board?
  - 모범답: Do I need to check my laptop, or can I take it on board?
  - 필수표현(정규식): `laptop|computer` / `carry|take|bring|cabin|on board|with me`
  - 못 알아들었을 때: Any other questions? ↳ 다른 질문 있으세요?
- **항공사 직원:** Yes, keep it in your carry-on. Here's your boarding pass. Gate 23.  
  ↳ 네, 기내 가방에 넣어 가세요. 탑승권 여기 있어요. 23번 게이트예요.

### 식당에서 주문하기 — `travel-restaurant`

- 상황: 식당에서 알레르기를 알리고 원하는 대로 주문하세요.
- 역할: 나 = 손님 / 상대 = 종업원
- 미션: 추천 묻기 → 알레르기 알리기 → 주문하기
- 패턴: `What do you recommend?` · `I'm allergic to ~` · `I'll have ~` · `Could I get it without ~?`

- *(장면)* 레스토랑에 자리를 잡았어요.
- **종업원:** Hi there! Are you ready to order?  
  ↳ 안녕하세요! 주문하시겠어요?
- **나 (손님)** — 지시: 아직이라고 하고, 뭘 추천하는지 물어보세요.  `미션: 추천 묻기`  `패턴: What do you recommend?`
  - 모범답: Not yet. What do you recommend?
  - 모범답: Hmm, what would you suggest?
  - 필수표현(정규식): `recommend|suggest|popular|best|good` / `what|any`
  - 못 알아들었을 때: Do you need a few more minutes? ↳ 시간이 좀 더 필요하세요?
- **종업원:** Our seafood pasta is very popular.  
  ↳ 해산물 파스타가 인기가 많아요.
- **나 (손님)** — 지시: 새우 알레르기가 있다고 말하세요.  `미션: 알레르기 알리기`  `패턴: I'm allergic to ~`
  - 모범답: Oh, I'm allergic to shrimp.
  - 모범답: Sorry, I'm allergic to shrimp. Is there shrimp in the pasta?
  - 필수표현(정규식): `allerg|can't eat|cannot eat` / `shrimp|seafood|prawn|shellfish`
  - 못 알아들었을 때: Is there anything I should know? ↳ 제가 알아야 할 게 있을까요?
- **[갈림길 A]**
  - **종업원:** No problem. The chicken salad is great, too. It comes with nuts.  
    ↳ 괜찮아요. 치킨 샐러드도 맛있어요. 견과류가 들어가요.
  - **나 (손님)** — 지시: 치킨 샐러드로 하되 견과류는 빼 달라고 주문하세요.  `미션: 주문하기`  `패턴: Could I get it without ~?`
    - 모범답: I'll have the chicken salad. Could I get it without nuts?
    - 모범답: Could I get the chicken salad without nuts?
    - 필수표현(정규식): `chicken|salad` / `without|no nuts|no |take out|leave out|have|get`
    - 못 알아들었을 때: So what would you like? ↳ 그럼 뭘로 하시겠어요?
- **[갈림길 B]**
  - **종업원:** Then how about our steak? It comes with fries.  
    ↳ 그럼 스테이크는 어떠세요? 감자튀김이 같이 나와요.
  - **나 (손님)** — 지시: 스테이크로 하고 미디엄으로 해 달라고 주문하세요.  `미션: 주문하기`  `패턴: I'll have ~`
    - 모범답: I'll have the steak, medium, please.
    - 모범답: The steak sounds good. Medium, please.
    - 필수표현(정규식): `steak` / `medium|rare|well`
    - 못 알아들었을 때: So what would you like? ↳ 그럼 뭘로 하시겠어요?
- **종업원:** Great choice. Anything to drink?  
  ↳ 좋은 선택이에요. 음료는요?
- **나 (손님)** — 지시: 탄산수 한 병 달라고 하세요.  `패턴: Can I get ~?`
  - 모범답: Can I get a sparkling water, please?
  - 모범답: I'll have a sparkling water.
  - 필수표현(정규식): `sparkling|soda|water|coke|juice` / `can i|could i|i'll|i will|please`
  - 못 알아들었을 때: Would you like anything to drink? ↳ 음료는 뭘로 하시겠어요?
- **종업원:** Coming right up!  
  ↳ 바로 가져다드릴게요!

### 길 묻고 버스 타기 — `travel-directions`

- 상황: 처음 온 도시에서 박물관 가는 길을 묻고 버스를 확인하세요.
- 역할: 나 = 여행자 / 상대 = 현지인
- 미션: 길 묻기 → 교통편 확인하기 → 소요 시간 묻기
- 패턴: `How do I get to ~?` · `Which bus goes to ~?` · `How long does it take?`

- *(장면)* 낯선 거리에서 지나가는 사람에게 말을 겁니다.
- **현지인:** Hi, you look a little lost. Can I help?  
  ↳ 안녕하세요, 길을 잃으신 것 같네요. 도와드릴까요?
- **나 (여행자)** — 지시: 시립 박물관에 어떻게 가는지 물어보세요.  `미션: 길 묻기`  `패턴: How do I get to ~?`
  - 모범답: Yes, please. How do I get to the City Museum?
  - 모범답: How can I get to the museum?
  - 필수표현(정규식): `museum` / `get to|go to|how|where|way`
  - 못 알아들었을 때: Where are you trying to go? ↳ 어디 가시려고요?
- **현지인:** It's a bit far to walk. You should take a bus.  
  ↳ 걸어가기엔 좀 멀어요. 버스를 타세요.
- **나 (여행자)** — 지시: 어느 버스가 박물관에 가는지 물어보세요.  `미션: 교통편 확인하기`  `패턴: Which bus goes to ~?`
  - 모범답: Which bus goes to the museum?
  - 모범답: What bus should I take?
  - 필수표현(정규식): `bus|number` / `which|what`
  - 못 알아들었을 때: Do you know which bus to take? ↳ 어느 버스 타는지 아세요?
- **[갈림길 A]**
  - **현지인:** Take the number 12 from that stop across the street.  
    ↳ 길 건너 정류장에서 12번을 타세요.
  - **나 (여행자)** — 지시: 거기까지 얼마나 걸리는지 물어보세요.  `미션: 소요 시간 묻기`  `패턴: How long does it take?`
    - 모범답: How long does it take to get there?
    - 모범답: How long is the ride?
    - 필수표현(정규식): `how long|how many minutes|take` / `take|get|there|ride`
    - 못 알아들었을 때: Anything else? ↳ 또 궁금한 거 있으세요?
- **[갈림길 B]**
  - **현지인:** The number 5, but it only comes every thirty minutes. Or you can take a taxi.  
    ↳ 5번인데 30분마다 와요. 아니면 택시를 타셔도 돼요.
  - **나 (여행자)** — 지시: 택시로는 얼마나 걸리는지 물어보세요.  `미션: 소요 시간 묻기`  `패턴: How long does it take?`
    - 모범답: How long does it take by taxi?
    - 모범답: By taxi, how long would it take?
    - 필수표현(정규식): `how long|how many minutes` / `taxi|cab|car`
    - 못 알아들었을 때: Anything else? ↳ 또 궁금한 거 있으세요?
- **현지인:** About fifteen minutes.  
  ↳ 15분쯤이요.
- **나 (여행자)** — 지시: 도와줘서 고맙다고 말하세요.  `패턴: Thanks for ~ing`
  - 모범답: Thank you so much for your help!
  - 모범답: Thanks for helping me.
  - 필수표현(정규식): `thank|thanks|appreciate`
  - 못 알아들었을 때: Is there anything else? ↳ 더 필요한 거 있으세요?
- **현지인:** You're welcome. Enjoy the museum!  
  ↳ 천만에요. 박물관 즐겁게 구경하세요!

### 옷 교환·환불하기 — `travel-return`

- 상황: 어제 산 재킷이 작아요. 가게에서 교환이나 환불을 요청하세요.
- 역할: 나 = 손님 / 상대 = 점원
- 미션: 용건 말하기 → 문제 설명하기 → 해결 방법 고르기
- 패턴: `I'd like to return ~` · `It's too ~` · `Do you have this in ~?`

- *(장면)* 영수증을 들고 옷 가게에 갔어요.
- **점원:** Hi! What can I do for you today?  
  ↳ 안녕하세요! 무엇을 도와드릴까요?
- **나 (손님)** — 지시: 어제 산 이 재킷을 반품하고 싶다고 말하세요.  `미션: 용건 말하기`  `패턴: I'd like to return ~`
  - 모범답: I'd like to return this jacket. I bought it yesterday.
  - 모범답: Hi, I'd like to return this jacket. I bought it here yesterday.
  - 필수표현(정규식): `return|exchange|refund|bring back` / `jacket|this`
  - 못 알아들었을 때: How can I help you? ↳ 어떻게 도와드릴까요?
- **점원:** Sure. Is there something wrong with it?  
  ↳ 네. 뭔가 문제가 있나요?
- **나 (손님)** — 지시: 너무 작다고 설명하세요.  `미션: 문제 설명하기`  `패턴: It's too ~`
  - 모범답: It's too small for me.
  - 모범답: It doesn't fit. It's too tight.
  - 필수표현(정규식): `small|tight|big|large|short` / `too|doesn't fit|does not fit|not fit`
  - 못 알아들었을 때: What's wrong with it? ↳ 뭐가 문제인가요?
- **[갈림길 A]**
  - **점원:** I see. Would you like to exchange it for a bigger size?  
    ↳ 그렇군요. 더 큰 사이즈로 교환하시겠어요?
  - **나 (손님)** — 지시: 라지 사이즈가 있는지 물어보세요.  `미션: 해결 방법 고르기`  `패턴: Do you have this in ~?`
    - 모범답: Yes. Do you have this in a large?
    - 모범답: Do you have it in a large?
    - 필수표현(정규식): `large|bigger|medium|size|\bl\b` / `have|got|is there|available`
    - 못 알아들었을 때: Which size would you like? ↳ 어떤 사이즈로 드릴까요?
- **[갈림길 B]**
  - **점원:** Do you have the receipt? We can give you a full refund.  
    ↳ 영수증 있으세요? 전액 환불해 드릴 수 있어요.
  - **나 (손님)** — 지시: 영수증이 여기 있다고 하고, 카드로 환불해 달라고 하세요.  `미션: 해결 방법 고르기`  `패턴: Could I ~?`
    - 모범답: Yes, here's the receipt. Could I get a refund to my card?
    - 모범답: Here it is. Can you put the refund on my card?
    - 필수표현(정규식): `receipt|here` / `refund|card|money|back`
    - 못 알아들었을 때: How would you like your refund? ↳ 환불은 어떻게 해 드릴까요?
- **점원:** All done! Is there anything else?  
  ↳ 다 됐어요! 더 필요한 거 있으세요?
- **나 (손님)** — 지시: 괜찮다고 하고 고맙다고 말하세요.  `패턴: That's all`
  - 모범답: No, that's all. Thank you!
  - 모범답: That's it. Thanks for your help.
  - 필수표현(정규식): `no|that's all|that's it|nothing|thank|thanks`
  - 못 알아들었을 때: Anything else today? ↳ 오늘 다른 건요?
- **점원:** Have a nice day!  
  ↳ 좋은 하루 되세요!

## 비즈니스 영어 (`data/rp-src/business.txt`)

### 회의 일정 미루기 — `biz-reschedule`

- 상황: 갑자기 일이 생겼어요. 팀장님에게 회의를 미룰 수 있는지 부탁하세요.
- 역할: 나 = 팀원 / 상대 = 팀장 데이비드
- 미션: 잠깐 시간 요청하기 → 일정 변경 요청하기 → 새 시간 확정하기
- 패턴: `Do you have a minute?` · `Can we push ~ to ~?` · `Does ~ work for you?`

- *(장면)* 회의 한 시간 전, 팀장님 자리로 갑니다.
- **팀장 데이비드:** Hi, what's up?  
  ↳ 안녕하세요, 무슨 일이에요?
- **나 (팀원)** — 지시: 잠깐 시간 있는지 물어보세요.  `미션: 잠깐 시간 요청하기`  `패턴: Do you have a minute?`
  - 모범답: Do you have a minute?
  - 모범답: Hi, have you got a second?
  - 필수표현(정규식): `minute|second|moment|time` / `have|got|do you`
  - 못 알아들었을 때: Do you need something? ↳ 뭐 필요한 거 있어요?
- **팀장 데이비드:** Sure. Go ahead.  
  ↳ 그럼요. 말해 봐요.
- **나 (팀원)** — 지시: 고객 전화가 급하게 잡혔다고 하고, 오늘 회의를 목요일로 미룰 수 있는지 물어보세요.  `미션: 일정 변경 요청하기`  `패턴: Can we push ~ to ~?`
  - 모범답: I have an urgent client call. Can we push today's meeting to Thursday?
  - 모범답: Could we move the meeting to Thursday?
  - 필수표현(정규식): `push|move|reschedule|postpone|change` / `thursday|later|another|tomorrow`
  - 못 알아들었을 때: So what do you need? ↳ 그래서 뭐가 필요해요?
- **[갈림길 A]**
  - **팀장 데이비드:** Thursday's fine. What time?  
    ↳ 목요일 좋아요. 몇 시요?
  - **나 (팀원)** — 지시: 오전 10시가 괜찮은지 물어보세요.  `미션: 새 시간 확정하기`  `패턴: Does ~ work for you?`
    - 모범답: Does ten a.m. work for you?
    - 모범답: How about ten in the morning?
    - 필수표현(정규식): `ten|10|eleven|11|nine|9|morning` / `work|okay|ok|good|fine|how about`
    - 못 알아들었을 때: What time is good for you? ↳ 몇 시가 좋아요?
- **[갈림길 B]**
  - **팀장 데이비드:** Thursday's busy for me. How about Friday?  
    ↳ 목요일은 바빠요. 금요일은 어때요?
  - **나 (팀원)** — 지시: 금요일 좋다고 하고, 오후 2시가 괜찮은지 물어보세요.  `미션: 새 시간 확정하기`  `패턴: Does ~ work for you?`
    - 모범답: Friday's good. Does two p.m. work for you?
    - 모범답: Friday works. How about two in the afternoon?
    - 필수표현(정규식): `two|2|three|3|afternoon|one|1` / `work|okay|ok|good|fine|how about`
    - 못 알아들었을 때: What time is good for you on Friday? ↳ 금요일 몇 시가 좋아요?
- **팀장 데이비드:** Perfect. I'll update the invite.  
  ↳ 좋아요. 초대 일정 바꿀게요.
- **나 (팀원)** — 지시: 이해해 줘서 고맙다고 말하세요.  `패턴: Thanks for ~ing`
  - 모범답: Thanks for understanding.
  - 모범답: Thank you. I appreciate it.
  - 필수표현(정규식): `thank|thanks|appreciate`
  - 못 알아들었을 때: Anything else? ↳ 다른 건요?

### 동료에게 업무 부탁하기 — `biz-request`

- 상황: 보고서 마감이 급해요. 옆자리 동료에게 자료를 부탁하세요.
- 역할: 나 = 나 / 상대 = 동료 사라
- 미션: 상황 설명하기 → 부탁하기 → 기한 정하기
- 패턴: `I'm working on ~` · `Could you ~ when you get a chance?` · `by ~`

- *(장면)* 사라의 자리에 가서 말을 겁니다.
- **동료 사라:** Hey, how's it going?  
  ↳ 안녕, 잘 돼 가요?
- **나 (나)** — 지시: 지금 분기 보고서를 작성 중이라고 말하세요.  `미션: 상황 설명하기`  `패턴: I'm working on ~`
  - 모범답: I'm working on the quarterly report.
  - 모범답: I'm working on the quarterly report right now.
  - 필수표현(정규식): `report` / `working on|writing|doing|preparing|finishing`
  - 못 알아들었을 때: What are you up to these days? ↳ 요즘 뭐 해요?
- **동료 사라:** Oh, that sounds like a lot of work.  
  ↳ 아, 일이 많겠네요.
- **나 (나)** — 지시: 시간 될 때 지난달 판매 자료를 보내 줄 수 있는지 부탁하세요.  `미션: 부탁하기`  `패턴: Could you ~ when you get a chance?`
  - 모범답: Could you send me last month's sales data when you get a chance?
  - 모범답: Could you send me last month's sales numbers when you get a chance?
  - 필수표현(정규식): `send|share|give|forward|email` / `data|numbers|figures|file|report|sales`
  - 못 알아들었을 때: Do you need anything from me? ↳ 저한테 필요한 거 있어요?
- **[갈림길 A]**
  - **동료 사라:** Sure. When do you need it?  
    ↳ 그럼요. 언제까지 필요해요?
  - **나 (나)** — 지시: 오늘 오후 3시까지 받을 수 있으면 좋겠다고 하세요.  `미션: 기한 정하기`  `패턴: It'd be great if you could ~`
    - 모범답: It'd be great if I could get it by three today.
    - 모범답: Could you send it by 3 p.m.?
    - 필수표현(정규식): `three|3|today|afternoon|noon|end of the day|eod|four|4` / `by|before|until`
    - 못 알아들었을 때: When should I send it? ↳ 언제 보내 드려야 해요?
- **[갈림길 B]**
  - **동료 사라:** I'm in meetings all morning. Is this afternoon okay?  
    ↳ 오전엔 회의가 계속 있어요. 오후도 괜찮아요?
  - **나 (나)** — 지시: 괜찮다고 하고, 5시 전까지만 보내 달라고 하세요.  `미션: 기한 정하기`  `패턴: by ~`
    - 모범답: That's fine. Just send it before five.
    - 모범답: Sure, by five is fine.
    - 필수표현(정규식): `five|5|four|4|end of the day|eod|today` / `by|before|until`
    - 못 알아들었을 때: So when do you need it? ↳ 그래서 언제 필요해요?
- **동료 사라:** No problem. I'll send it over.  
  ↳ 문제없어요. 보내 드릴게요.

### 실수 보고하고 해결하기 — `biz-mistake`

- 상황: 고객에게 잘못된 파일을 보냈어요. 팀장님에게 솔직하게 보고하고 해결책을 말하세요.
- 역할: 나 = 팀원 / 상대 = 팀장 에밀리
- 미션: 실수 인정하기 → 상황 설명하기 → 해결책 제시하기
- 패턴: `I dropped the ball on ~` · `I accidentally ~` · `I'll take care of ~`

- *(장면)* 팀장님 자리로 가서 조심스럽게 말을 꺼냅니다.
- **팀장 에밀리:** You look worried. Is everything okay?  
  ↳ 걱정 있어 보이네요. 괜찮아요?
- **나 (팀원)** — 지시: 실수를 했다고 솔직하게 말하세요.  `미션: 실수 인정하기`  `패턴: I dropped the ball on ~`
  - 모범답: I'm afraid I made a mistake.
  - 모범답: Sorry, I dropped the ball on something.
  - 필수표현(정규식): `mistake|dropped the ball|messed up|my fault|error|wrong` / `i|made|my`
  - 못 알아들었을 때: What's going on? ↳ 무슨 일이에요?
- **팀장 에밀리:** Okay. What happened?  
  ↳ 그래요. 무슨 일인데요?
- **나 (팀원)** — 지시: 실수로 고객에게 예전 파일을 보냈다고 설명하세요.  `미션: 상황 설명하기`  `패턴: I accidentally ~`
  - 모범답: I accidentally sent the old file to the client.
  - 모범답: I sent the wrong version to the client by mistake.
  - 필수표현(정규식): `sent|send|emailed` / `old|wrong|previous|draft` / `client|customer`
  - 못 알아들었을 때: Can you tell me exactly what happened? ↳ 정확히 무슨 일이 있었는지 말해 줄래요?
- **[갈림길 A]**
  - **팀장 에밀리:** Hmm. Did they notice?  
    ↳ 음. 고객이 알아챘어요?
  - **나 (팀원)** — 지시: 아직은 아닌 것 같다고 하고, 지금 바로 맞는 파일을 보내겠다고 하세요.  `미션: 해결책 제시하기`  `패턴: I'll take care of ~`
    - 모범답: I don't think so. I'll send the right file right away.
    - 모범답: Not yet. I'll take care of it now and send the correct version.
    - 필수표현(정규식): `send|resend|fix|correct|right|take care` / `now|right away|immediately|today|i'll|i will`
    - 못 알아들었을 때: What are you going to do about it? ↳ 어떻게 할 거예요?
- **[갈림길 B]**
  - **팀장 에밀리:** Yes, they just emailed me about it.  
    ↳ 네, 방금 그 일로 저한테 메일이 왔어요.
  - **나 (팀원)** — 지시: 고객에게 직접 사과 메일과 맞는 파일을 보내겠다고 하세요.  `미션: 해결책 제시하기`  `패턴: I'll take care of ~`
    - 모범답: I'll email them an apology and send the correct file.
    - 모범답: I'll take care of it. I'll email the client an apology and attach the correct file.
    - 필수표현(정규식): `apolog|sorry|email|call` / `send|right|correct|file|take care`
    - 못 알아들었을 때: So how will you fix it? ↳ 그럼 어떻게 해결할 거예요?
- **팀장 에밀리:** Thanks for telling me quickly. Please double-check next time.  
  ↳ 빨리 말해 줘서 고마워요. 다음엔 꼭 다시 확인해 줘요.
- **나 (팀원)** — 지시: 다음엔 꼭 다시 확인하겠다고 말하세요.  `패턴: I'll make sure ~`
  - 모범답: I'll make sure to double-check next time.
  - 모범답: I'll make sure I check the attachment next time.
  - 필수표현(정규식): `check|careful|sure|won't happen|not happen` / `i'll|i will|next time|again`
  - 못 알아들었을 때: Okay? ↳ 알겠죠?

### 진행 상황 공유하기 — `biz-update`

- 상황: 아침 회의에서 프로젝트 진행 상황을 보고하세요.
- 역할: 나 = 팀원 / 상대 = 팀장 마크
- 미션: 진행 상황 말하기 → 문제 알리기 → 도움 요청하기
- 패턴: `~ is on track` · `We're short on ~` · `Can we ~?`

- *(장면)* 주간 회의에서 내 차례가 됐어요.
- **팀장 마크:** Let's hear from you. How's the website project going?  
  ↳ 들어 볼게요. 웹사이트 프로젝트는 어떻게 돼 가요?
- **나 (팀원)** — 지시: 일정대로 잘 진행되고 있다고 말하세요.  `미션: 진행 상황 말하기`  `패턴: ~ is on track`
  - 모범답: It's on track. We'll finish the design this week.
  - 모범답: It's going well. Everything is on schedule.
  - 필수표현(정규식): `on track|on schedule|going well|going fine|good|fine` / `it|project|we|it's`
  - 못 알아들었을 때: How is it going? ↳ 어떻게 돼 가요?
- **팀장 마크:** Great. Any problems?  
  ↳ 좋아요. 문제는 없어요?
- **나 (팀원)** — 지시: 개발자가 부족하다고 말하세요.  `미션: 문제 알리기`  `패턴: We're short on ~`
  - 모범답: We're short on developers.
  - 모범답: We need more people. We don't have enough developers.
  - 필수표현(정규식): `short|need more|not enough|lack` / `developer|people|staff|engineer|hand`
  - 못 알아들었을 때: Is anything slowing you down? ↳ 늦어지게 하는 게 있어요?
- **[갈림길 A]**
  - **팀장 마크:** I see. What do you need?  
    ↳ 그렇군요. 뭐가 필요해요?
  - **나 (팀원)** — 지시: 다른 팀에서 개발자 한 명을 2주 동안 빌릴 수 있는지 물어보세요.  `미션: 도움 요청하기`  `패턴: Can we ~?`
    - 모범답: Can we borrow a developer from another team for two weeks?
    - 모범답: Could we get one more developer for two weeks?
    - 필수표현(정규식): `borrow|get|bring|add|another|extra|one more` / `developer|person|engineer|someone|help`
    - 못 알아들었을 때: What can I do to help? ↳ 제가 뭘 도와줄까요?
- **[갈림길 B]**
  - **팀장 마크:** Hiring will take months.  
    ↳ 채용하려면 몇 달 걸려요.
  - **나 (팀원)** — 지시: 그럼 마감을 1주일 늦출 수 있는지 물어보세요.  `미션: 도움 요청하기`  `패턴: Can we ~?`
    - 모범답: Then can we push the deadline back a week?
    - 모범답: Could we extend the deadline by one week?
    - 필수표현(정규식): `deadline|launch|date` / `push|move|extend|delay|later|week`
    - 못 알아들었을 때: So what do you suggest? ↳ 그럼 어떻게 하자는 거예요?
- **팀장 마크:** Let me check and get back to you today.  
  ↳ 확인해 보고 오늘 다시 알려 줄게요.

### 회의에서 의견 말하기 — `biz-opinion`

- 상황: 새 광고 아이디어 회의에서 동의하지 않는 의견을 부드럽게 말하세요.
- 역할: 나 = 팀원 / 상대 = 동료 제이크
- 미션: 의견 묻기 → 부드럽게 반대하기 → 대안 제안하기
- 패턴: `What's your take on ~?` · `I see your point, but ~` · `How about we ~?`

- *(장면)* 마케팅 회의 중이에요. 제이크가 TV 광고를 제안했어요.
- **동료 제이크:** I think we should spend most of the budget on TV ads.  
  ↳ 예산 대부분을 TV 광고에 써야 한다고 생각해요.
- **나 (팀원)** — 지시: 다른 팀원들은 어떻게 생각하는지 물어보세요.  `미션: 의견 묻기`  `패턴: What's your take on ~?`
  - 모범답: Interesting. What's everyone's take on that?
  - 모범답: What do you all think about that?
  - 필수표현(정규식): `what|how` / `think|take|opinion|feel`
  - 못 알아들었을 때: Does anyone have thoughts? ↳ 다른 의견 있는 분?
- **동료 제이크:** Let's start with you. What do you think?  
  ↳ 당신부터 들어 볼게요. 어떻게 생각해요?
- **나 (팀원)** — 지시: 무슨 말인지 알겠지만, 우리 고객은 대부분 20대라고 말하세요.  `미션: 부드럽게 반대하기`  `패턴: I see your point, but ~`
  - 모범답: I see your point, but most of our customers are in their twenties.
  - 모범답: I see what you mean, but most of our customers are in their twenties.
  - 필수표현(정규식): `but|however` / `young|twenties|20s|online|social|customers|students`
  - 못 알아들었을 때: So, do you agree? ↳ 그래서, 동의해요?
- **[갈림길 A]**
  - **동료 제이크:** So you think TV isn't the right choice?  
    ↳ 그럼 TV가 맞지 않다는 거예요?
  - **나 (팀원)** — 지시: SNS 광고를 먼저 해 보는 건 어떠냐고 제안하세요.  `미션: 대안 제안하기`  `패턴: How about we ~?`
    - 모범답: How about we try social media ads first?
    - 모범답: Why don't we start with Instagram ads?
    - 필수표현(정규식): `social|instagram|online|youtube|sns|tiktok` / `how about|why don't|what if|maybe|could|should|let's`
    - 못 알아들었을 때: Then what do you suggest? ↳ 그럼 뭘 제안해요?
- **[갈림길 B]**
  - **동료 제이크:** TV still works for big brands, though.  
    ↳ 그래도 큰 브랜드엔 TV가 아직 효과가 있어요.
  - **나 (팀원)** — 지시: 예산을 반반 나눠서 두 가지를 비교해 보자고 제안하세요.  `미션: 대안 제안하기`  `패턴: How about we ~?`
    - 모범답: How about we split the budget and compare both?
    - 모범답: How about we spend half on TV ads and half on social media ads and see which works better?
    - 필수표현(정규식): `half|split|both|divide|50` / `how about|why don't|what if|maybe|could|should|let's`
    - 못 알아들었을 때: So what's your idea? ↳ 그래서 아이디어가 뭐예요?
- **동료 제이크:** That's a fair idea. Let's discuss it with the team lead.  
  ↳ 괜찮은 생각이네요. 팀장님과 이야기해 봐요.

## 전화·화상회의 (`data/rp-src/phone.txt`)

### 치과 예약 변경 전화 — `phone-dentist`

- 상황: 다음 주 치과 예약을 다른 날로 바꾸려고 전화했어요.
- 역할: 나 = 환자 / 상대 = 치과 접수 직원
- 미션: 나를 밝히기 → 예약 변경 요청하기 → 새 시간 정하기
- 패턴: `Hi, this is ~` · `I need to reschedule ~` · `Do you have anything ~?`

- *(장면)* 치과에 전화를 겁니다.
- **치과 접수 직원:** Smile Dental, how can I help you?  
  ↳ 스마일 치과입니다. 무엇을 도와드릴까요?
- **나 (환자)** — 지시: 김준이라고 자신을 밝히세요.  `미션: 나를 밝히기`  `패턴: Hi, this is ~`
  - 모범답: Hi, this is Jun Kim.
  - 모범답: Hello, my name is Jun Kim.
  - 필수표현(정규식): `this is|my name is|i'm|i am` / `jun|kim`
  - 못 알아들었을 때: May I have your name, please? ↳ 성함이 어떻게 되세요?
- **치과 접수 직원:** Hi, Mr. Kim. What can I do for you?  
  ↳ 안녕하세요, 김준 님. 무엇을 도와드릴까요?
- **나 (환자)** — 지시: 화요일 예약을 다른 날로 바꿔야 한다고 말하세요.  `미션: 예약 변경 요청하기`  `패턴: I need to reschedule ~`
  - 모범답: I need to reschedule my appointment on Tuesday.
  - 모범답: I'd like to change my Tuesday appointment.
  - 필수표현(정규식): `reschedule|change|move` / `appointment|tuesday|booking`
  - 못 알아들었을 때: Are you calling about your appointment? ↳ 예약 때문에 전화하셨나요?
- **[갈림길 A]**
  - **치과 접수 직원:** No problem. We have Thursday at four.  
    ↳ 괜찮아요. 목요일 4시가 비어 있어요.
  - **나 (환자)** — 지시: 더 이른 시간은 없는지 물어보세요.  `미션: 새 시간 정하기`  `패턴: Do you have anything ~?`
    - 모범답: Do you have anything earlier?
    - 모범답: Is there anything in the morning?
    - 필수표현(정규식): `earlier|morning|before|sooner` / `have|anything|any|available|is there`
    - 못 알아들었을 때: Does that time work for you? ↳ 그 시간 괜찮으세요?
  - **치과 접수 직원:** We have Thursday at ten a.m., too.  
    ↳ 목요일 오전 10시도 있어요.
  - **나 (환자)** — 지시: 오전 10시로 하겠다고 말하세요.  `패턴: ~ works for me`
    - 모범답: Ten a.m. works for me.
    - 모범답: Perfect. I'll take ten.
    - 필수표현(정규식): `ten|10|that|it` / `works|good|great|perfect|fine|i'll take|okay|ok`
    - 못 알아들었을 때: Shall I book that for you? ↳ 그 시간으로 잡아 드릴까요?
- **[갈림길 B]**
  - **치과 접수 직원:** I'm sorry, next week is fully booked. The earliest is Monday the 15th.  
    ↳ 죄송해요, 다음 주는 꽉 찼어요. 가장 빠른 날이 15일 월요일이에요.
  - **나 (환자)** — 지시: 15일 오전에 가능한 시간이 있는지 물어보세요.  `미션: 새 시간 정하기`  `패턴: Do you have anything ~?`
    - 모범답: Do you have anything in the morning on the 15th?
    - 모범답: Is there anything available that morning?
    - 필수표현(정규식): `morning|a\.m|am|early` / `have|anything|any|available|is there`
    - 못 알아들었을 때: What time would you like? ↳ 몇 시가 좋으세요?
  - **치과 접수 직원:** Yes, nine thirty.  
    ↳ 네, 9시 반이요.
  - **나 (환자)** — 지시: 좋다고, 그 시간으로 해 달라고 말하세요.  `패턴: ~ works for me`
    - 모범답: That works for me. Please book it.
    - 모범답: Great, I'll take nine thirty.
    - 필수표현(정규식): `works|good|great|perfect|fine|take|okay|ok|book`
    - 못 알아들었을 때: Shall I book that for you? ↳ 그 시간으로 잡아 드릴까요?
- **치과 접수 직원:** You're all set. See you then!  
  ↳ 예약 완료됐어요. 그때 뵐게요!

### 부재중 상대에게 메시지 남기기 — `phone-message`

- 상황: 거래처 담당자와 통화하려 했는데 자리에 없대요. 메시지를 남기세요.
- 역할: 나 = 나 / 상대 = 거래처 직원
- 미션: 통화 요청하기 → 메시지 남기기 → 연락처 알려 주기
- 패턴: `Can I speak to ~?` · `Can I leave a message?` · `I'm calling about ~`

- *(장면)* 거래처에 전화를 겁니다.
- **거래처 직원:** Good morning, Bright Design.  
  ↳ 안녕하세요, 브라이트 디자인입니다.
- **나 (나)** — 지시: 박 선생님과 통화할 수 있는지 물어보세요.  `미션: 통화 요청하기`  `패턴: Can I speak to ~?`
  - 모범답: Hi, can I speak to Ms. Park, please?
  - 모범답: Could I talk to Ms. Park, please?
  - 필수표현(정규식): `speak|talk` / `park|ms\.|mr\.|with`
  - 못 알아들었을 때: Who would you like to speak to? ↳ 누구와 통화하시겠어요?
- **거래처 직원:** I'm sorry, she's in a meeting right now.  
  ↳ 죄송해요, 지금 회의 중이세요.
- **나 (나)** — 지시: 메시지를 남겨도 되는지 물어보세요.  `미션: 메시지 남기기`  `패턴: Can I leave a message?`
  - 모범답: Can I leave a message?
  - 모범답: Could I leave her a message?
  - 필수표현(정규식): `leave|take` / `message`
  - 못 알아들었을 때: Would you like to call back later? ↳ 나중에 다시 전화하시겠어요?
- **거래처 직원:** Sure. Go ahead.  
  ↳ 네. 말씀하세요.
- **나 (나)** — 지시: 디자인 시안 건으로 전화했다고 전해 달라고 하세요.  `미션: 메시지 남기기`  `패턴: I'm calling about ~`
  - 모범답: Could you tell her I'm calling about the new design draft?
  - 모범답: Please tell her I called about the design project.
  - 필수표현(정규식): `calling about|about|regarding` / `design|draft|proposal|project`
  - 못 알아들었을 때: What is it regarding? ↳ 어떤 일 때문이세요?
- **[갈림길 A]**
  - **거래처 직원:** Got it. Does she have your number?  
    ↳ 알겠어요. 선생님이 번호를 알고 계세요?
  - **나 (나)** — 지시: 번호를 알려 주세요: 010-555-1234.  `미션: 연락처 알려 주기`  `패턴: My number is ~`
    - 모범답: My number is 010-555-1234.
    - 모범답: It's 010-555-1234.
    - 필수표현(정규식): `number|it's|it is` / `010|555|1234|five|one two`
    - 못 알아들었을 때: What's your number? ↳ 번호가 어떻게 되세요?
- **[갈림길 B]**
  - **거래처 직원:** Okay. Can she email you instead?  
    ↳ 네. 대신 메일로 연락드려도 될까요?
  - **나 (나)** — 지시: 괜찮다고 하고, 메일 주소를 알려 주세요: jun@abc.com.  `미션: 연락처 알려 주기`  `패턴: My email is ~`
    - 모범답: Sure. My email is jun@abc.com.
    - 모범답: That's fine. It's jun at abc dot com.
    - 필수표현(정규식): `email|e-mail|it's|address` / `jun|abc|@|at`
    - 못 알아들었을 때: What's your email? ↳ 메일 주소가 어떻게 되세요?
- **거래처 직원:** I'll make sure she gets the message.  
  ↳ 메시지 꼭 전해 드릴게요.

### 화상회의 연결 문제 — `phone-video`

- 상황: 화상회의 중에 소리가 끊기고 화면 공유가 필요해요. 문제를 알리고 해결하세요.
- 역할: 나 = 발표자 / 상대 = 동료 리사
- 미션: 소리 문제 알리기 → 해결 시도하기 → 화면 공유하기
- 패턴: `I can't hear you very well` · `Let me try ~` · `Let me share my screen`

- *(장면)* 화상회의가 시작됐어요.
- **동료 리사:** Hi everyone, can you... see the... are we... ready?  
  ↳ 안녕하세요 여러분, …보이… 세요… 준비… 됐어요? (소리가 끊겨요)
- **나 (발표자)** — 지시: 소리가 잘 안 들린다고 말하세요.  `미션: 소리 문제 알리기`  `패턴: I can't hear you very well`
  - 모범답: Sorry, I can't hear you very well.
  - 모범답: Your audio is breaking up.
  - 필수표현(정규식): `hear|audio|sound|breaking` / `can't|cannot|not|bad|well|breaking|cutting`
  - 못 알아들었을 때: Can you hear me okay? ↳ 제 소리 잘 들려요?
- **동료 리사:** Oh, sorry. Is this better?  
  ↳ 아, 미안해요. 이제 나아졌어요?
- **[갈림길 A]**
  - **나 (발표자)** — 지시: 아직도 끊긴다고 하고, 다시 들어와 보겠다고 하세요.  `미션: 해결 시도하기`  `패턴: Let me try ~`
    - 모범답: It's still breaking up. Let me try rejoining.
    - 모범답: Still bad. I'll try reconnecting.
    - 필수표현(정규식): `rejoin|reconnect|leave|log|join|try` / `let me|i'll|i will|try`
    - 못 알아들었을 때: What should we do? ↳ 어떻게 할까요?
  - **동료 리사:** Okay, we'll wait.  
    ↳ 네, 기다릴게요.
  - *(장면)* 다시 들어오니 소리가 잘 들려요.
- **[갈림길 B]**
  - **나 (발표자)** — 지시: 이제 잘 들린다고 말하세요.  `미션: 해결 시도하기`  `패턴: I can hear you ~`
    - 모범답: Yes, I can hear you now.
    - 모범답: Much better, thanks. It's clear now.
    - 필수표현(정규식): `hear|better|clear|fine|good` / `now|yes|much|perfect`
    - 못 알아들었을 때: Is the sound okay now? ↳ 이제 소리 괜찮아요?
- **동료 리사:** Great. Can you show us the slides?  
  ↳ 좋아요. 슬라이드 보여 줄래요?
- **나 (발표자)** — 지시: 화면을 공유하겠다고 하고, 잘 보이는지 물어보세요.  `미션: 화면 공유하기`  `패턴: Let me share my screen`
  - 모범답: Let me share my screen. Can you see it?
  - 모범답: Sure, I'm sharing my screen now. Can you see the slides?
  - 필수표현(정규식): `shar` / `screen|slides` / `see|visible|can you|showing`
  - 못 알아들었을 때: Are you going to share it? ↳ 공유해 주실래요?
- **동료 리사:** Yes, we can see it. Go ahead.  
  ↳ 네, 보여요. 시작하세요.

### 식당 예약 전화 — `phone-restaurant`

- 상황: 토요일 저녁 식당 예약을 전화로 잡으세요.
- 역할: 나 = 손님 / 상대 = 식당 직원
- 미션: 예약 요청하기 → 인원과 시간 말하기 → 특별 요청하기
- 패턴: `I'd like to make a reservation ~` · `for ~ people` · `Could we ~?`

- *(장면)* 식당에 전화를 겁니다.
- **식당 직원:** Thank you for calling Bella Italia.  
  ↳ 벨라 이탈리아에 전화 주셔서 감사합니다.
- **나 (손님)** — 지시: 토요일 저녁 예약을 하고 싶다고 말하세요.  `미션: 예약 요청하기`  `패턴: I'd like to make a reservation ~`
  - 모범답: Hi, I'd like to make a reservation for Saturday evening.
  - 모범답: I'd like to book a table for Saturday dinner.
  - 필수표현(정규식): `reservation|book|table` / `saturday|dinner|evening`
  - 못 알아들었을 때: How can I help you? ↳ 무엇을 도와드릴까요?
- **식당 직원:** Sure. For how many people, and what time?  
  ↳ 네. 몇 분이시고 몇 시인가요?
- **나 (손님)** — 지시: 4명이고 7시라고 말하세요.  `미션: 인원과 시간 말하기`  `패턴: for ~ people`
  - 모범답: Four people, at seven, please.
  - 모범답: For four people at 7 p.m.
  - 필수표현(정규식): `four|4` / `seven|7`
  - 못 알아들었을 때: How many people, and what time? ↳ 몇 분이고 몇 시인가요?
- **[갈림길 A]**
  - **식당 직원:** We have a table at seven. Anything else?  
    ↳ 7시에 자리가 있어요. 다른 요청 있으세요?
  - **나 (손님)** — 지시: 창가 자리로 해 줄 수 있는지 물어보세요.  `미션: 특별 요청하기`  `패턴: Could we ~?`
    - 모범답: Could we have a table by the window?
    - 모범답: Could we sit at a table by the window?
    - 필수표현(정규식): `window` / `could|can|possible|would|seat|table`
    - 못 알아들었을 때: Do you have any requests? ↳ 요청 사항 있으세요?
- **[갈림길 B]**
  - **식당 직원:** We're fully booked at seven, but we have a table at seven thirty.  
    ↳ 7시는 예약이 다 찼는데, 7시 반에는 자리가 있어요.
  - **나 (손님)** — 지시: 괜찮다고 하고, 생일이라 케이크를 가져가도 되는지 물어보세요.  `미션: 특별 요청하기`  `패턴: Could we ~?`
    - 모범답: That's fine. It's a birthday. Could we bring a cake?
    - 모범답: Seven thirty is okay. Can we bring a birthday cake?
    - 필수표현(정규식): `cake` / `could|can|okay|ok|bring|allowed`
    - 못 알아들었을 때: Is there anything else? ↳ 다른 건 없으세요?
- **식당 직원:** No problem. May I have your name?  
  ↳ 그럼요. 성함이 어떻게 되세요?
- **나 (손님)** — 지시: 이수진이라고 이름을 알려 주세요.  `패턴: It's ~`
  - 모범답: It's Sujin Lee.
  - 모범답: My name is Sujin Lee.
  - 필수표현(정규식): `lee|sujin|su-jin` / `it's|it is|name|under|my`
  - 못 알아들었을 때: May I have your name? ↳ 성함이 어떻게 되세요?
- **식당 직원:** Thank you, Ms. Lee. See you on Saturday!  
  ↳ 감사합니다. 토요일에 뵐게요!

### 원치 않는 영업 전화 거절하기 — `phone-spam`

- 상황: 모르는 번호로 보험 영업 전화가 왔어요. 정중하지만 분명하게 거절하세요.
- 역할: 나 = 나 / 상대 = 영업 사원
- 미션: 상대 확인하기 → 거절하기 → 연락 중단 요청하기
- 패턴: `Who's calling, please?` · `I'm not interested, thanks` · `Please don't ~`

- *(장면)* 모르는 번호로 전화가 왔어요.
- **영업 사원:** Hi there! Do you have a minute to talk about your future?  
  ↳ 안녕하세요! 고객님의 미래에 대해 잠깐 이야기 나눌 수 있을까요?
- **나 (나)** — 지시: 누구시냐고 물어보세요.  `미션: 상대 확인하기`  `패턴: Who's calling, please?`
  - 모범답: Sorry, who's calling, please?
  - 모범답: Who is this?
  - 필수표현(정규식): `who` / `calling|this|you|speaking`
  - 못 알아들었을 때: Can I have a minute of your time? ↳ 잠깐 시간 내주실 수 있나요?
- **영업 사원:** I'm Tom from SafeLife Insurance. We have a great new plan for you.  
  ↳ 세이프라이프 보험의 톰입니다. 좋은 새 상품이 있어요.
- **나 (나)** — 지시: 관심 없다고 정중하게 말하세요.  `미션: 거절하기`  `패턴: I'm not interested, thanks`
  - 모범답: I'm not interested, thanks.
  - 모범답: No, thank you. I don't need any insurance.
  - 필수표현(정규식): `not interested|no thank|no, thank|don't need|do not need` / `i'm|i am|thank|no`
  - 못 알아들었을 때: Would you like to hear more? ↳ 더 들어 보시겠어요?
- **[갈림길 A]**
  - **영업 사원:** It's only five minutes! You'll love it.  
    ↳ 5분이면 돼요! 마음에 드실 거예요.
  - **나 (나)** — 지시: 정말 관심 없다고 하고, 다시 전화하지 말아 달라고 하세요.  `미션: 연락 중단 요청하기`  `패턴: Please don't ~`
    - 모범답: I'm really not interested. Please don't call me again.
    - 모범답: Please take me off your list.
    - 필수표현(정규식): `don't call|do not call|stop calling|remove|take me off|no more calls` / `please|again|list`
    - 못 알아들었을 때: Why not? ↳ 왜요?
- **[갈림길 B]**
  - **영업 사원:** Okay. Can I call you back next week?  
    ↳ 알겠어요. 다음 주에 다시 전화드려도 될까요?
  - **나 (나)** — 지시: 아니라고 하고, 연락처 목록에서 지워 달라고 하세요.  `미션: 연락 중단 요청하기`  `패턴: Please ~`
    - 모범답: No. Please remove my number from your list.
    - 모범답: Please don't call me again.
    - 필수표현(정규식): `remove|take me off|delete|don't call|do not call|stop calling` / `please|list|number|again`
    - 못 알아들었을 때: Is there a better time? ↳ 더 좋은 시간이 있을까요?
- **영업 사원:** All right. Sorry to bother you.  
  ↳ 알겠습니다. 방해해서 죄송해요.

## 스몰토크·리액션 (`data/rp-src/smalltalk.txt`)

### 파티에서 처음 만난 사람 — `st-party`

- 상황: 친구 생일 파티에서 처음 보는 사람과 대화를 시작하세요.
- 역할: 나 = 나 / 상대 = 처음 만난 알렉스
- 미션: 인사하고 이름 말하기 → 공통점 찾기 → 대화 이어 가기
- 패턴: `Nice to meet you` · `How do you know ~?` · `What about you?`

- *(장면)* 생일 파티, 음료를 들고 서 있는데 옆 사람과 눈이 마주쳤어요.
- **처음 만난 알렉스:** Hi! I don't think we've met. I'm Alex.  
  ↳ 안녕하세요! 처음 뵙는 것 같네요. 저는 알렉스예요.
- **나 (나)** — 지시: 반갑다고 하고 이름이 민지라고 말하세요.  `미션: 인사하고 이름 말하기`  `패턴: Nice to meet you`
  - 모범답: Nice to meet you, Alex. I'm Minji.
  - 모범답: Hi, Alex. I'm Minji. Nice to meet you.
  - 필수표현(정규식): `nice|good|great|pleasure` / `meet|minji|i'm|name`
  - 못 알아들었을 때: And you are? ↳ 성함이 어떻게 되세요?
- **처음 만난 알렉스:** So, how do you know Sarah?  
  ↳ 그런데 사라랑은 어떻게 아는 사이예요?
- **나 (나)** — 지시: 대학 친구라고 하고, 알렉스는 어떻게 아는지 물어보세요.  `미션: 공통점 찾기`  `패턴: What about you?`
  - 모범답: We went to college together. What about you?
  - 모범답: She's my friend from university. How do you know her?
  - 필수표현(정규식): `college|university|school|work|friend` / `what about you|how about you|and you|how do you know`
  - 못 알아들었을 때: And how do you know her? ↳ 그쪽은 어떻게 알아요?
- **[갈림길 A]**
  - **처음 만난 알렉스:** We work together. We're both designers.  
    ↳ 같이 일해요. 둘 다 디자이너예요.
  - **나 (나)** — 지시: 멋지다고 하고, 어떤 디자인을 하는지 물어보세요.  `미션: 대화 이어 가기`  `패턴: What kind of ~?`
    - 모범답: Cool! What kind of design do you do?
    - 모범답: That's great. What do you design?
    - 필수표현(정규식): `what kind|what sort|what type|what do you design|which` / `design`
    - 못 알아들었을 때: Any questions? ↳ 궁금한 거 있어요?
- **[갈림길 B]**
  - **처음 만난 알렉스:** We play tennis together on Sundays.  
    ↳ 일요일마다 같이 테니스를 쳐요.
  - **나 (나)** — 지시: 테니스 친 지 얼마나 됐는지 물어보세요.  `미션: 대화 이어 가기`  `패턴: How long have you ~?`
    - 모범답: Oh nice! How long have you played tennis?
    - 모범답: How long have you been playing?
    - 필수표현(정규식): `how long` / `play|tennis|been`
    - 못 알아들었을 때: Do you play any sports? ↳ 운동하는 거 있어요?
- **처음 만난 알렉스:** For about five years. It's been fun.  
  ↳ 5년쯤 됐어요. 재미있어요.
- **나 (나)** — 지시: 재밌겠다고 맞장구치세요.  `패턴: Sounds like ~`
  - 모범답: That sounds like fun!
  - 모범답: Sounds great!
  - 필수표현(정규식): `sound|cool|great|fun|nice|awesome|interesting|amazing`
  - 못 알아들었을 때: What do you think? ↳ 어떻게 생각해요?

### 오랜만에 만난 친구 — `st-reunion`

- 상황: 길에서 오랜만에 대학 동기를 만났어요. 근황을 나누고 다음 약속을 잡으세요.
- 역할: 나 = 나 / 상대 = 대학 동기 준호
- 미션: 반갑게 인사하기 → 근황 말하기 → 다음 만남 제안하기
- 패턴: `Long time no see` · `I've been ~ing lately` · `Let's ~ sometime`

- *(장면)* 길을 걷다가 누가 이름을 불러요.
- **대학 동기 준호:** Hey! Is that you? Wow!  
  ↳ 어! 너 맞지? 와!
- **나 (나)** — 지시: 오랜만이라고 반갑게 인사하세요.  `미션: 반갑게 인사하기`  `패턴: Long time no see`
  - 모범답: Long time no see!
  - 모범답: Wow, it's been a while!
  - 필수표현(정규식): `long time|been a while|been ages|been forever|so good to see|great to see` / ``
  - 못 알아들었을 때: Don't you remember me? ↳ 나 기억 안 나?
- **대학 동기 준호:** How have you been?  
  ↳ 어떻게 지냈어?
- **나 (나)** — 지시: 요즘 새 일을 시작해서 바빴다고 말하세요.  `미션: 근황 말하기`  `패턴: I've been ~ing lately`
  - 모범답: I've been really busy lately. I started a new job.
  - 모범답: I've been pretty busy lately. I just started a new job.
  - 필수표현(정규식): `busy|working|job|new` / `been|lately|these days|recently`
  - 못 알아들었을 때: What have you been up to? ↳ 요즘 뭐 하고 지냈어?
- **[갈림길 A]**
  - **대학 동기 준호:** Congrats! Where do you work now?  
    ↳ 축하해! 지금 어디서 일해?
  - **나 (나)** — 지시: 광고 회사에서 일한다고 하고, 준호는 어떻게 지냈는지 물어보세요.  `패턴: What about you?`
    - 모범답: I work at an ad agency. What about you? How have you been?
    - 모범답: I work in marketing. How about you?
    - 필수표현(정규식): `ad|advertising|marketing|company|work` / `what about you|how about you|and you|how have you been`
    - 못 알아들었을 때: And you? ↳ 너는?
- **[갈림길 B]**
  - **대학 동기 준호:** Same here. Work is crazy.  
    ↳ 나도 그래. 일이 장난 아니야.
  - **나 (나)** — 지시: 무슨 말인지 안다고 공감하고, 요즘 뭐 하는지 물어보세요.  `패턴: I know, right?`
    - 모범답: I know, right? What are you working on these days?
    - 모범답: I totally get it. How's your job going?
    - 필수표현(정규식): `know|get it|same|totally|understand` / `what|how`
    - 못 알아들었을 때: So how are things with you? ↳ 너는 요즘 어때?
- **대학 동기 준호:** Not bad. Hey, we should catch up properly.  
  ↳ 나쁘지 않아. 야, 제대로 한번 만나야겠다.
- **나 (나)** — 지시: 다음 주에 저녁 같이 먹자고 제안하세요.  `미션: 다음 만남 제안하기`  `패턴: Let's ~ sometime`
  - 모범답: Let's grab dinner next week!
  - 모범답: How about dinner sometime next week?
  - 필수표현(정규식): `dinner|lunch|coffee|drink|eat` / `let's|how about|why don't|want to|should`
  - 못 알아들었을 때: So, what do you say? ↳ 그래서 어때?
- **대학 동기 준호:** Sounds great. I'll text you!  
  ↳ 좋아. 문자할게!

### 월요일 아침 동료와 주말 이야기 — `st-weekend`

- 상황: 월요일 아침 사무실에서 동료와 주말 이야기를 나누세요.
- 역할: 나 = 나 / 상대 = 동료 에이미
- 미션: 주말 안부 묻기 → 내 주말 이야기하기 → 반응하기
- 패턴: `How was your weekend?` · `I went ~` · `Sounds like ~`

- *(장면)* 월요일 아침, 커피를 들고 자리에 앉았어요.
- **동료 에이미:** Good morning!  
  ↳ 좋은 아침이에요!
- **나 (나)** — 지시: 인사하고 주말은 어땠는지 물어보세요.  `미션: 주말 안부 묻기`  `패턴: How was your weekend?`
  - 모범답: Morning! How was your weekend?
  - 모범답: Good morning! Did you have a good weekend?
  - 필수표현(정규식): `weekend` / `how was|how's|how did|good|nice`
  - 못 알아들었을 때: Is everything okay? ↳ 괜찮아요?
- **동료 에이미:** It was great. I went camping with my family. How about you?  
  ↳ 좋았어요. 가족이랑 캠핑 갔어요. 당신은요?
- **나 (나)** — 지시: 친구들과 등산을 갔다고 말하세요.  `미션: 내 주말 이야기하기`  `패턴: I went ~`
  - 모범답: I went hiking with my friends.
  - 모범답: I went to the mountains with some friends.
  - 필수표현(정규식): `went|go|did|had` / `hik|mountain|climb`
  - 못 알아들었을 때: What did you do? ↳ 뭐 했어요?
- **[갈림길 A]**
  - **동료 에이미:** Nice! Which mountain?  
    ↳ 좋네요! 어느 산이요?
  - **나 (나)** — 지시: 북한산에 갔는데 경치가 정말 좋았다고 말하세요.  `패턴: It was ~`
    - 모범답: Bukhansan. The view was amazing!
    - 모범답: We went to Bukhansan. It was beautiful.
    - 필수표현(정규식): `bukhansan|mountain|bukhan` / `view|beautiful|amazing|great|nice`
    - 못 알아들었을 때: Where did you go? ↳ 어디 갔어요?
- **[갈림길 B]**
  - **동료 에이미:** Wasn't it raining on Saturday?  
    ↳ 토요일에 비 오지 않았어요?
  - **나 (나)** — 지시: 일요일에 가서 날씨가 좋았다고 말하세요.  `패턴: It was ~`
    - 모범답: We went on Sunday. The weather was great.
    - 모범답: Yes, so we went on Sunday. It was sunny.
    - 필수표현(정규식): `sunday` / `weather|sunny|nice|good|great|clear`
    - 못 알아들었을 때: Did the weather hold up? ↳ 날씨는 괜찮았어요?
- **동료 에이미:** I fell asleep at seven last night. I'm so tired.  
  ↳ 어젯밤 7시에 잠들었어요. 너무 피곤해요.
- **나 (나)** — 지시: 피곤하겠다고 반응해 주세요.  `미션: 반응하기`  `패턴: I bet ~ / You must be ~`
  - 모범답: I bet you're exhausted!
  - 모범답: You must be so tired.
  - 필수표현(정규식): `bet|must|sound|poor|oh no|wow` / `tired|exhausted|fun|busy|weekend`
  - 못 알아들었을 때: What do you think? ↳ 어떻게 생각해요?
- **동료 에이미:** Ha, I need more coffee.  
  ↳ 하하, 커피가 더 필요해요.

### 칭찬하고 받기 — `st-compliment`

- 상황: 동료의 새 헤어스타일을 칭찬하고, 대화를 이어 가세요.
- 역할: 나 = 나 / 상대 = 동료 케빈
- 미션: 칭찬하기 → 질문하기 → 칭찬에 답하기
- 패턴: `I love your ~` · `Where did you ~?` · `Thanks, ~`

- *(장면)* 동료 케빈이 머리를 짧게 자르고 출근했어요.
- **동료 케빈:** Morning.  
  ↳ 좋은 아침이에요.
- **나 (나)** — 지시: 새 헤어스타일이 너무 좋다고 칭찬하세요.  `미션: 칭찬하기`  `패턴: I love your ~`
  - 모범답: I love your new haircut!
  - 모범답: Your new hairstyle looks great!
  - 필수표현(정규식): `hair|haircut|look|style` / `love|like|great|nice|cool|looks good|suits`
  - 못 알아들었을 때: Do you notice anything different? ↳ 뭔가 달라진 거 보여요?
- **동료 케빈:** Oh, thanks! I wasn't sure about it.  
  ↳ 아, 고마워요! 긴가민가했거든요.
- **나 (나)** — 지시: 정말 잘 어울린다고 하고, 어디서 잘랐는지 물어보세요.  `미션: 질문하기`  `패턴: Where did you ~?`
  - 모범답: It really suits you. Where did you get it cut?
  - 모범답: Where did you go? It looks great.
  - 필수표현(정규식): `where` / `cut|get|go|do|salon`
  - 못 알아들었을 때: Any questions? ↳ 궁금한 거 있어요?
- **동료 케빈:** At a small place near the station. By the way, nice jacket!  
  ↳ 역 근처 작은 가게에서요. 그런데 재킷 멋지네요!
- **[갈림길 A]**
  - **나 (나)** — 지시: 고맙다고 하고, 세일할 때 샀다고 말하세요.  `미션: 칭찬에 답하기`  `패턴: Thanks, ~`
    - 모범답: Thanks! I got it on sale.
    - 모범답: Thank you! It was on sale.
    - 필수표현(정규식): `thank|thanks|appreciate` / `sale|cheap|discount|deal|bought|got`
    - 못 알아들었을 때: Is it new? ↳ 새 거예요?
- **[갈림길 B]**
  - **나 (나)** — 지시: 고맙다고 하고, 언니가 선물해 줬다고 말하세요.  `미션: 칭찬에 답하기`  `패턴: Thanks, ~`
    - 모범답: Thanks! It was a gift from my sister.
    - 모범답: Thank you. My sister gave it to me.
    - 필수표현(정규식): `thank|thanks|appreciate` / `sister|gift|present|gave`
    - 못 알아들었을 때: Where did you get it? ↳ 어디서 샀어요?
- **동료 케빈:** Lucky you!  
  ↳ 좋겠다!

### 대화 마무리하고 자리 뜨기 — `st-leaving`

- 상황: 모임에서 이야기하던 사람에게 자연스럽게 인사하고 먼저 떠나세요.
- 역할: 나 = 나 / 상대 = 지인 레이첼
- 미션: 떠나야 한다고 말하기 → 다음을 기약하기 → 안부 전하기
- 패턴: `I should get going` · `Let's ~ sometime` · `Say hi to ~ for me`

- *(장면)* 모임이 길어지고 있어요. 내일 일찍 일어나야 해요.
- **지인 레이첼:** ...and that's how we ended up in Paris!  
  ↳ …그렇게 해서 파리까지 가게 됐지 뭐예요!
- **나 (나)** — 지시: 재밌었다고 하고, 이제 가 봐야 한다고 말하세요.  `미션: 떠나야 한다고 말하기`  `패턴: I should get going`
  - 모범답: That's amazing. I should get going, though.
  - 모범답: What a story! I have to head out now.
  - 필수표현(정규식): `get going|go|leave|head|take off` / `should|have to|need to|gotta|better`
  - 못 알아들었을 때: Is everything okay? ↳ 무슨 일 있어요?
- **지인 레이첼:** Oh, already?  
  ↳ 아, 벌써요?
- **나 (나)** — 지시: 내일 아침 일찍 일이 있다고 설명하세요.  `패턴: I have to ~`
  - 모범답: I have to get up early tomorrow.
  - 모범답: I have an early meeting tomorrow morning.
  - 필수표현(정규식): `early|morning|tomorrow` / `work|meeting|up|have|get`
  - 못 알아들었을 때: Why so early? ↳ 왜 그렇게 일찍요?
- **[갈림길 A]**
  - **지인 레이첼:** I understand. It was great talking with you.  
    ↳ 이해해요. 이야기 나눠서 즐거웠어요.
  - **나 (나)** — 지시: 나도 그렇다고 하고, 다음에 커피 한잔하자고 하세요.  `미션: 다음을 기약하기`  `패턴: Let's ~ sometime`
    - 모범답: Me too. Let's grab coffee sometime.
    - 모범답: You too. We should catch up again soon.
    - 필수표현(정규식): `coffee|lunch|dinner|drink|meet|catch up` / `let's|we should|sometime|soon|again`
    - 못 알아들었을 때: Should we meet again? ↳ 다음에 또 볼까요?
- **[갈림길 B]**
  - **지인 레이첼:** Do you want to share a taxi?  
    ↳ 택시 같이 탈래요?
  - **나 (나)** — 지시: 고맙지만 버스 타고 간다고 하고, 다음에 또 보자고 하세요.  `미션: 다음을 기약하기`  `패턴: Let's ~ sometime`
    - 모범답: Thanks, but I'll take the bus. Let's get together again sometime.
    - 모범답: That's okay, I'll take the subway. See you next time!
    - 필수표현(정규식): `bus|subway|walk|okay|fine` / `next time|again|sometime|soon|see you`
    - 못 알아들었을 때: So how are you getting home? ↳ 집에는 어떻게 가요?
- **지인 레이첼:** Sure! Have a good night.  
  ↳ 그래요! 좋은 밤 보내요.
- **나 (나)** — 지시: 남편분께 안부 전해 달라고 하세요.  `미션: 안부 전하기`  `패턴: Say hi to ~ for me`
  - 모범답: Say hi to your husband for me.
  - 모범답: Please give my regards to your husband.
  - 필수표현(정규식): `say hi|say hello|give my|tell|regards` / `husband|him|for me`
  - 못 알아들었을 때: Anything else? ↳ 또 할 말 있어요?
- **지인 레이첼:** I will. Bye!  
  ↳ 그럴게요. 안녕히 가세요!

## 병원·약국·응급 (`data/rp-src/medical.txt`)

### 병원 접수하기 — `med-reception`

- 상황: 처음 가는 병원 접수 창구에서 진료를 신청하세요.
- 역할: 나 = 환자 / 상대 = 접수 직원
- 미션: 처음 왔다고 말하기 → 진료 요청하기 → 보험 확인하기
- 패턴: `It's my first time here` · `I'd like to see a doctor ~` · `Do you take ~?`

- *(장면)* 동네 병원 접수 창구 앞이에요.
- **접수 직원:** Hi, have you been here before?  
  ↳ 안녕하세요, 전에 오신 적 있으세요?
- **나 (환자)** — 지시: 처음 왔다고 말하세요.  `미션: 처음 왔다고 말하기`  `패턴: It's my first time here`
  - 모범답: No, it's my first time here.
  - 모범답: This is my first visit.
  - 필수표현(정규식): `first time|first visit|never been|new patient` / ``
  - 못 알아들었을 때: Is this your first visit? ↳ 처음 오셨어요?
- **접수 직원:** Okay. What brings you in today?  
  ↳ 네. 오늘 어떻게 오셨어요?
- **나 (환자)** — 지시: 목이 아파서 진료를 받고 싶다고 말하세요.  `미션: 진료 요청하기`  `패턴: I'd like to see a doctor ~`
  - 모범답: I'd like to see a doctor about my sore throat.
  - 모범답: I have a sore throat. Can I see a doctor?
  - 필수표현(정규식): `throat|cough|fever|cold` / `see|doctor|check|appointment`
  - 못 알아들었을 때: What seems to be the problem? ↳ 어디가 불편하세요?
- **[갈림길 A]**
  - **접수 직원:** Sure. Please fill out this form.  
    ↳ 네. 이 서류 작성해 주세요.
  - **나 (환자)** — 지시: 서류를 받으며, 여행자 보험이 되는지 물어보세요.  `미션: 보험 확인하기`  `패턴: Do you take ~?`
    - 모범답: Okay. Do you take travel insurance?
    - 모범답: Sure. Can I use my travel insurance here?
    - 필수표현(정규식): `insurance` / `take|accept|cover|use|work`
    - 못 알아들었을 때: Do you have any questions? ↳ 궁금한 점 있으세요?
- **[갈림길 B]**
  - **접수 직원:** The wait is about forty minutes. Is that okay?  
    ↳ 대기 시간이 40분쯤인데 괜찮으세요?
  - **나 (환자)** — 지시: 괜찮다고 하고, 해외 보험이 되는지 물어보세요.  `미션: 보험 확인하기`  `패턴: Do you take ~?`
    - 모범답: That's okay. Do you take international insurance?
    - 모범답: That works for me. Do you take international travel insurance?
    - 필수표현(정규식): `insurance` / `take|accept|cover|use|work`
    - 못 알아들었을 때: Anything else? ↳ 다른 건요?
- **접수 직원:** Yes, we do. Please have a seat.  
  ↳ 네, 됩니다. 앉아서 기다려 주세요.

### 증상 설명하기 — `med-symptoms`

- 상황: 진료실에서 의사에게 증상을 정확하게 설명하세요.
- 역할: 나 = 환자 / 상대 = 의사
- 미션: 증상 말하기 → 기간 말하기 → 통증 정도 말하기
- 패턴: `I have a ~` · `I've had ~ for ~` · `It's a ~ pain`

- *(장면)* 진료실에 들어왔어요.
- **의사:** Hello. What seems to be the problem?  
  ↳ 안녕하세요. 어디가 불편하세요?
- **나 (환자)** — 지시: 머리가 아프고 열이 있다고 말하세요.  `미션: 증상 말하기`  `패턴: I have a ~`
  - 모범답: I have a headache and a fever.
  - 모범답: My head hurts, and I have a fever.
  - 필수표현(정규식): `headache|head` / `fever|temperature|hot`
  - 못 알아들었을 때: How are you feeling? ↳ 몸이 어떠세요?
- **의사:** I see. How long have you had these symptoms?  
  ↳ 그렇군요. 증상이 얼마나 됐어요?
- **나 (환자)** — 지시: 3일 됐다고 말하세요.  `미션: 기간 말하기`  `패턴: I've had ~ for ~`
  - 모범답: I've had them for three days.
  - 모범답: For about three days.
  - 필수표현(정규식): `three|3|few` / `day`
  - 못 알아들었을 때: When did it start? ↳ 언제부터 그랬어요?
- **[갈림길 A]**
  - **의사:** What kind of headache is it?  
    ↳ 어떤 두통이에요?
  - **나 (환자)** — 지시: 욱신거리는 통증이라고 말하세요.  `미션: 통증 정도 말하기`  `패턴: It's a ~ pain`
    - 모범답: It's a throbbing pain.
    - 모범답: It's a pounding headache.
    - 필수표현(정규식): `throbbing|pounding|sharp|dull|constant` / `pain|ache|it's|it is`
    - 못 알아들었을 때: Can you describe the pain? ↳ 통증을 설명해 주시겠어요?
- **[갈림길 B]**
  - **의사:** On a scale of one to ten, how bad is the pain?  
    ↳ 1에서 10이면 통증이 얼마나 심해요?
  - **나 (환자)** — 지시: 7 정도라고 말하세요.  `미션: 통증 정도 말하기`  `패턴: On a scale of 1 to 10, it's ~`
    - 모범답: It's about a seven.
    - 모범답: Maybe a seven.
    - 필수표현(정규식): `seven|7|six|6|eight|8` / `about|it's|it is|maybe|around`
    - 못 알아들었을 때: How bad is it? ↳ 얼마나 심해요?
- **의사:** Okay. Let me check your throat.  
  ↳ 네. 목 좀 볼게요.
- **나 (환자)** — 지시: 심각한 건지 물어보세요.  `패턴: Is it serious?`
  - 모범답: Is it serious?
  - 모범답: Should I be worried?
  - 필수표현(정규식): `serious|bad|worr|dangerous` / `is it|should i|is this`
  - 못 알아들었을 때: Any questions? ↳ 궁금한 점 있으세요?
- **의사:** Don't worry. It looks like the flu.  
  ↳ 걱정 마세요. 독감 같네요.

### 약국에서 약 사기 — `med-pharmacy`

- 상황: 약국에서 감기약을 사고 복용법을 확인하세요.
- 역할: 나 = 손님 / 상대 = 약사
- 미션: 필요한 약 말하기 → 복용법 묻기 → 주의사항 확인하기
- 패턴: `I need something for ~` · `How often should I take ~?` · `Is it okay to ~?`

- *(장면)* 약국에 들어왔어요.
- **약사:** Hi, how can I help you?  
  ↳ 안녕하세요, 무엇을 도와드릴까요?
- **나 (손님)** — 지시: 기침에 먹을 약이 필요하다고 말하세요.  `미션: 필요한 약 말하기`  `패턴: I need something for ~`
  - 모범답: I need something for a cough.
  - 모범답: I'm looking for something for a cough.
  - 필수표현(정규식): `cough|cold` / `need|something|medicine|looking for`
  - 못 알아들었을 때: What do you need? ↳ 뭐가 필요하세요?
- **약사:** This cough syrup works well.  
  ↳ 이 기침 시럽이 잘 들어요.
- **나 (손님)** — 지시: 얼마나 자주 먹어야 하는지 물어보세요.  `미션: 복용법 묻기`  `패턴: How often should I take ~?`
  - 모범답: How often should I take it?
  - 모범답: How many times a day should I take this?
  - 필수표현(정규식): `how often|how many times|how much|when` / `take|drink|use`
  - 못 알아들었을 때: Do you have any questions? ↳ 궁금한 점 있으세요?
- **[갈림길 A]**
  - **약사:** Three times a day after meals, as it says on the label.  
    ↳ 라벨에 적힌 대로 하루 세 번 식후에 드세요.
  - **나 (손님)** — 지시: 먹고 운전해도 괜찮은지 물어보세요.  `미션: 주의사항 확인하기`  `패턴: Is it okay to ~?`
    - 모범답: Is it okay to drive after taking it?
    - 모범답: Can I drive after I take it?
    - 필수표현(정규식): `drive|driving` / `okay|ok|can i|safe|alright|all right`
    - 못 알아들었을 때: Anything else? ↳ 다른 건요?
- **[갈림길 B]**
  - **약사:** Every six hours, no more than four times a day. It's on the label.  
    ↳ 6시간마다 드시고 하루 네 번을 넘으면 안 돼요. 라벨에도 적혀 있어요.
  - **나 (손님)** — 지시: 술을 마셔도 괜찮은지 물어보세요.  `미션: 주의사항 확인하기`  `패턴: Is it okay to ~?`
    - 모범답: Is it okay to drink alcohol with it?
    - 모범답: Can I have a beer while I'm taking this?
    - 필수표현(정규식): `drink|alcohol|beer|wine` / `okay|ok|can i|safe|alright|all right`
    - 못 알아들었을 때: Anything else? ↳ 다른 건요?
- **약사:** Better not. It can make you drowsy.  
  ↳ 안 하시는 게 좋아요. 졸음이 올 수 있어요.
- **나 (손님)** — 지시: 알겠다고 하고 고맙다고 말하세요.  `패턴: Got it, thanks`
  - 모범답: Got it. Thank you!
  - 모범답: Okay, thanks for telling me.
  - 필수표현(정규식): `thank|thanks|got it|okay|ok|see`
  - 못 알아들었을 때: Is that clear? ↳ 이해되셨어요?

### 응급 상황 신고하기 — `med-emergency`

- 상황: 길에서 사람이 쓰러졌어요. 911에 전화해서 상황을 알리세요.
- 역할: 나 = 신고자 / 상대 = 911 상담원
- 미션: 사고 알리기 → 상태 설명하기 → 위치 알리기
- 패턴: `There's been ~` · `He's ~` · `I'm on ~ / near ~`

- *(장면)* 길에서 남자가 갑자기 쓰러졌어요. 911에 전화합니다.
- **911 상담원:** 911, what's your emergency?  
  ↳ 911입니다. 무슨 일이세요?
- **나 (신고자)** — 지시: 남자가 쓰러졌다고, 구급차가 필요하다고 말하세요.  `미션: 사고 알리기`  `패턴: There's been ~`
  - 모범답: A man just collapsed. We need an ambulance!
  - 모범답: Someone fainted on the street. Please send an ambulance!
  - 필수표현(정규식): `collapse|fell|fainted|passed out|down` / `man|someone|person|he|ambulance`
  - 못 알아들었을 때: What happened? ↳ 무슨 일이에요?
- **911 상담원:** Okay. Is he breathing?  
  ↳ 알겠어요. 숨은 쉬고 있어요?
- **[갈림길 A]**
  - **나 (신고자)** — 지시: 숨은 쉬는데 의식이 없다고 말하세요.  `미션: 상태 설명하기`  `패턴: He's ~`
    - 모범답: He's breathing, but he's unconscious.
    - 모범답: He's breathing, but he's not responding.
    - 필수표현(정규식): `breathing` / `unconscious|not awake|not responding|won't wake|isn't awake|not moving`
    - 못 알아들었을 때: Can you check on him? ↳ 상태를 확인해 줄 수 있어요?
- **[갈림길 B]**
  - **나 (신고자)** — 지시: 숨을 안 쉬는 것 같다고 말하세요.  `미션: 상태 설명하기`  `패턴: He's ~`
    - 모범답: I don't think he's breathing!
    - 모범답: He's not breathing!
    - 필수표현(정규식): `not breathing|isn't breathing|no breath|stopped breathing|can't breathe|think he's breathing` / ``
    - 못 알아들었을 때: Can you check his breathing? ↳ 숨 쉬는지 확인해 줄래요?
  - **911 상담원:** Stay calm. I'll tell you how to do CPR.  
    ↳ 침착하세요. 심폐소생술 방법을 알려 드릴게요.
- **911 상담원:** Where are you right now?  
  ↳ 지금 어디세요?
- **나 (신고자)** — 지시: 메인가 시청 앞이라고 말하세요.  `미션: 위치 알리기`  `패턴: I'm on ~ / near ~`
  - 모범답: I'm on Main Street, in front of City Hall.
  - 모범답: We're near City Hall on Main Street.
  - 필수표현(정규식): `main|city hall` / `on|near|in front|at|by`
  - 못 알아들었을 때: What's your location? ↳ 위치가 어디예요?
- **911 상담원:** The ambulance is on the way. Stay with him.  
  ↳ 구급차가 가고 있어요. 곁에 있어 주세요.

### 검사 결과 듣고 질문하기 — `med-results`

- 상황: 검사 결과를 듣고 궁금한 점을 의사에게 물어보세요.
- 역할: 나 = 환자 / 상대 = 의사
- 미션: 결과 묻기 → 다음 단계 묻기 → 생활 주의사항 묻기
- 패턴: `What do the results show?` · `Do I need to ~?` · `Should I ~?`

- *(장면)* 일주일 뒤, 검사 결과를 들으러 병원에 왔어요.
- **의사:** Hello again. Your test results are back.  
  ↳ 다시 오셨네요. 검사 결과가 나왔어요.
- **나 (환자)** — 지시: 결과가 어떻게 나왔는지 물어보세요.  `미션: 결과 묻기`  `패턴: What do the results show?`
  - 모범답: What do the results show?
  - 모범답: How do the results look?
  - 필수표현(정규식): `result` / `what|how|show|say|look`
  - 못 알아들었을 때: Would you like to hear the results? ↳ 결과 들어 보시겠어요?
- **의사:** Your blood pressure is a little high.  
  ↳ 혈압이 조금 높아요.
- **나 (환자)** — 지시: 약을 먹어야 하는지 물어보세요.  `미션: 다음 단계 묻기`  `패턴: Do I need to ~?`
  - 모범답: Do I need to take medicine?
  - 모범답: Should I take any medication?
  - 필수표현(정규식): `medicine|medication|pill|drug` / `need|have to|should|do i`
  - 못 알아들었을 때: Any questions about that? ↳ 그 부분 궁금한 거 있으세요?
- **[갈림길 A]**
  - **의사:** Not yet. Let's try changing your diet first.  
    ↳ 아직은요. 먼저 식단부터 바꿔 봐요.
  - **나 (환자)** — 지시: 소금을 줄여야 하는지 물어보세요.  `미션: 생활 주의사항 묻기`  `패턴: Should I ~?`
    - 모범답: Should I eat less salt?
    - 모범답: Do I need to cut down on salt?
    - 필수표현(정규식): `salt|salty|sodium` / `should|need|less|cut|reduce|avoid`
    - 못 알아들었을 때: What would you like to know? ↳ 뭐가 궁금하세요?
- **[갈림길 B]**
  - **의사:** Yes, let's start with a medication to lower your blood pressure.  
    ↳ 네, 혈압을 낮추는 약부터 시작해 봐요.
  - **나 (환자)** — 지시: 운동을 해도 괜찮은지 물어보세요.  `미션: 생활 주의사항 묻기`  `패턴: Is it okay to ~?`
    - 모범답: Is it okay to exercise?
    - 모범답: Can I still work out?
    - 필수표현(정규식): `exercise|work out|working out|run|gym|walk` / `okay|ok|can i|should|safe`
    - 못 알아들었을 때: What would you like to know? ↳ 뭐가 궁금하세요?
- **의사:** Yes. Walking thirty minutes a day is great. Come back in a month.  
  ↳ 네. 하루 30분 걷기가 좋아요. 한 달 뒤에 다시 오세요.

## 면접·커리어 (`data/rp-src/career.txt`)

### 면접 자기소개 — `car-intro`

- 상황: 영어 면접이 시작됐어요. 간단히 자신을 소개하세요.
- 역할: 나 = 지원자 / 상대 = 면접관
- 미션: 이름과 직업 말하기 → 경력 말하기 → 전공 말하기
- 패턴: `My name is ~ and I'm a ~` · `I've been working as ~ for ~` · `I majored in ~`

- *(장면)* 면접실에 들어와 자리에 앉았어요.
- **면접관:** Thanks for coming in today. Could you introduce yourself?  
  ↳ 오늘 와 주셔서 감사해요. 자기소개 부탁드려요.
- **나 (지원자)** — 지시: 이름이 민지이고 마케팅 전문가라고 소개하세요.  `미션: 이름과 직업 말하기`  `패턴: My name is ~ and I'm a ~`
  - 모범답: My name is Minji, and I'm a marketing specialist.
  - 모범답: I'm Minji. I work in marketing.
  - 필수표현(정규식): `minji|my name` / `marketing|marketer|specialist`
  - 못 알아들었을 때: Could you tell me your name? ↳ 성함을 말씀해 주시겠어요?
- **면접관:** Nice to meet you, Minji. How long have you worked in marketing?  
  ↳ 반가워요, 민지 씨. 마케팅 일은 얼마나 하셨어요?
- **나 (지원자)** — 지시: 5년째 일하고 있다고 말하세요.  `미션: 경력 말하기`  `패턴: I've been working as ~ for ~`
  - 모범답: I've been working in marketing for five years.
  - 모범답: For five years now.
  - 필수표현(정규식): `five|5` / `year`
  - 못 알아들었을 때: How long have you been in this field? ↳ 이 분야에 얼마나 계셨어요?
- **[갈림길 A]**
  - **면접관:** And what did you study in college?  
    ↳ 대학에서는 뭘 공부하셨어요?
  - **나 (지원자)** — 지시: 경영학을 전공했다고 말하세요.  `미션: 전공 말하기`  `패턴: I majored in ~`
    - 모범답: I majored in business administration.
    - 모범답: I studied business management.
    - 필수표현(정규식): `business|management|administration` / `major|studied|degree`
    - 못 알아들었을 때: What was your major? ↳ 전공이 뭐였어요?
- **[갈림길 B]**
  - **면접관:** Do you have a degree related to marketing?  
    ↳ 마케팅 관련 학위가 있으세요?
  - **나 (지원자)** — 지시: 아니요, 심리학을 전공했는데 도움이 많이 됐다고 말하세요.  `미션: 전공 말하기`  `패턴: I majored in ~`
    - 모범답: No, I majored in psychology, but it's helped me understand what customers want.
    - 모범답: Actually, I studied psychology. It helps me understand customers.
    - 필수표현(정규식): `psychology` / `major|studied|degree`
    - 못 알아들었을 때: What did you study? ↳ 무엇을 공부하셨어요?
- **면접관:** Interesting. Thank you.  
  ↳ 흥미롭네요. 감사합니다.

### 강점과 약점 답하기 — `car-strength`

- 상황: 면접관이 강점과 약점을 물어봐요. 예시와 함께 답하세요.
- 역할: 나 = 지원자 / 상대 = 면접관
- 미션: 강점 말하기 → 예시 들기 → 약점과 개선 노력 말하기
- 패턴: `One of my strengths is ~` · `For example, ~` · `My weakness is ~, but ~`

- *(장면)* 면접 중반, 질문이 이어집니다.
- **면접관:** What would you say is your biggest strength?  
  ↳ 가장 큰 강점이 뭐라고 생각하세요?
- **나 (지원자)** — 지시: 꼼꼼함이 강점 중 하나라고 말하세요.  `미션: 강점 말하기`  `패턴: One of my strengths is ~`
  - 모범답: One of my strengths is my attention to detail.
  - 모범답: I'm very detail-oriented.
  - 필수표현(정규식): `detail|careful|organized|thorough` / `strength|i'm|i am|good at`
  - 못 알아들었을 때: What are you good at? ↳ 무엇을 잘하세요?
- **면접관:** Can you give me an example?  
  ↳ 예를 들어 주시겠어요?
- **나 (지원자)** — 지시: 예를 들어, 보고서 오류를 찾아 큰 실수를 막았다고 말하세요.  `미션: 예시 들기`  `패턴: For example, ~`
  - 모범답: For example, I found an error in a report and prevented a big mistake.
  - 모범답: Once, I caught a mistake in our budget report.
  - 필수표현(정규식): `example|once|last year` / `error|mistake|problem|found|caught`
  - 못 알아들었을 때: Could you tell me more? ↳ 조금 더 말씀해 주시겠어요?
- **[갈림길 A]**
  - **면접관:** Great. And what about your weaknesses?  
    ↳ 좋아요. 그럼 약점은요?
  - **나 (지원자)** — 지시: 발표가 약점이지만 수업을 듣고 있다고 말하세요.  `미션: 약점과 개선 노력 말하기`  `패턴: My weakness is ~, but ~`
    - 모범답: My weakness is public speaking, but I'm taking a class.
    - 모범답: I'm not great at presentations, but I'm taking a public speaking class.
    - 필수표현(정규식): `public speaking|presentation|speaking` / `but|however|class|course|practic|working on`
    - 못 알아들었을 때: Is there anything you'd like to improve? ↳ 개선하고 싶은 점이 있으세요?
- **[갈림길 B]**
  - **면접관:** What do your coworkers say you could improve?  
    ↳ 동료들은 어떤 점을 개선하면 좋다고 하나요?
  - **나 (지원자)** — 지시: 일을 너무 많이 맡는 편이지만 거절하는 법을 배우고 있다고 말하세요.  `미션: 약점과 개선 노력 말하기`  `패턴: My weakness is ~, but ~`
    - 모범답: I tend to take on too much, but I'm learning to say no.
    - 모범답: My weakness is taking on too many tasks, but I'm learning to say no.
    - 필수표현(정규식): `too much|too many|take on|say no|many things` / `but|learning|working on|now|try`
    - 못 알아들었을 때: What could you improve? ↳ 무엇을 개선할 수 있을까요?
- **면접관:** That's a good answer.  
  ↳ 좋은 답변이네요.

### 지원 동기와 역질문 — `car-motivation`

- 상황: 지원 동기를 말하고, 마지막에 면접관에게 질문하세요.
- 역할: 나 = 지원자 / 상대 = 면접관
- 미션: 지원 동기 말하기 → 맞는 인재인 이유 말하기 → 면접관에게 질문하기
- 패턴: `The reason I applied is ~` · `I'd be a good fit because ~` · `Could you tell me more about ~?`

- *(장면)* 면접이 거의 끝나 가요.
- **면접관:** Why did you apply for this position?  
  ↳ 이 자리에 왜 지원하셨어요?
- **나 (지원자)** — 지시: 회사의 친환경 제품이 좋아서 지원했다고 말하세요.  `미션: 지원 동기 말하기`  `패턴: The reason I applied is ~`
  - 모범답: The reason I applied is that I really like your eco-friendly products.
  - 모범답: I applied because I love your green products.
  - 필수표현(정규식): `reason|applied|apply|because` / `eco|green|environment|sustainab|product`
  - 못 알아들었을 때: What made you apply? ↳ 지원한 계기가 뭐예요?
- **면접관:** And why should we hire you?  
  ↳ 왜 당신을 뽑아야 할까요?
- **나 (지원자)** — 지시: 이 업계를 잘 알아서 잘 맞을 거라고 말하세요.  `미션: 맞는 인재인 이유 말하기`  `패턴: I'd be a good fit because ~`
  - 모범답: I'd be a good fit because I know this industry well.
  - 모범답: I have the right experience, and I know the market well.
  - 필수표현(정규식): `fit|right person|match|because|experience` / `industry|market|field|experience|know`
  - 못 알아들었을 때: What makes you a good fit? ↳ 어떤 점이 잘 맞나요?
- **[갈림길 A]**
  - **면접관:** Do you have any questions for us?  
    ↳ 저희에게 궁금한 점 있으세요?
  - **나 (지원자)** — 지시: 팀에 대해 더 말해 줄 수 있는지 물어보세요.  `미션: 면접관에게 질문하기`  `패턴: Could you tell me more about ~?`
    - 모범답: Could you tell me more about the team?
    - 모범답: What is the team like?
    - 필수표현(정규식): `tell me|more about|what is|what's|how` / `team`
    - 못 알아들었을 때: Any questions? ↳ 질문 있으세요?
- **[갈림길 B]**
  - **면접관:** We're almost out of time. Anything you'd like to ask?  
    ↳ 시간이 거의 다 됐어요. 물어보고 싶은 거 있으세요?
  - **나 (지원자)** — 지시: 다음 채용 절차가 무엇인지 물어보세요.  `미션: 면접관에게 질문하기`  `패턴: What's the next step ~?`
    - 모범답: What's the next step in the process?
    - 모범답: When can I expect to hear back?
    - 필수표현(정규식): `next step|next stage|what happens|process|hear back` / `what|when`
    - 못 알아들었을 때: Do you have any questions? ↳ 질문 있으세요?
- **면접관:** Good question. We'll contact you by Friday.  
  ↳ 좋은 질문이에요. 금요일까지 연락드릴게요.
- **나 (지원자)** — 지시: 시간 내 줘서 고맙다고 말하세요.  `패턴: Thank you for ~`
  - 모범답: Thank you for your time today.
  - 모범답: Thanks for the opportunity.
  - 필수표현(정규식): `thank|thanks|appreciate` / `time|opportunity|today`
  - 못 알아들었을 때: Anything else? ↳ 더 하실 말씀 있으세요?

### 연봉 협상하기 — `car-salary`

- 상황: 합격 연락을 받았어요. 정중하게 연봉을 협상하세요.
- 역할: 나 = 합격자 / 상대 = 인사 담당자
- 미션: 제안에 감사하기 → 희망 연봉 말하기 → 조정 요청하기
- 패턴: `I appreciate the offer, but ~` · `I'm looking for a salary of ~` · `Would it be possible to ~?`

- *(장면)* 인사 담당자에게서 전화가 왔어요.
- **인사 담당자:** We'd like to offer you the job! The salary is fifty million won.  
  ↳ 합격을 알려 드려요! 연봉은 5천만 원입니다.
- **나 (합격자)** — 지시: 제안은 감사하지만 조금 더 기대했다고 말하세요.  `미션: 제안에 감사하기`  `패턴: I appreciate the offer, but ~`
  - 모범답: I appreciate the offer, but I was hoping for a bit more.
  - 모범답: I appreciate the offer, but I was hoping for a little more.
  - 필수표현(정규식): `appreciate|thank|thanks` / `but|however|hoping|expected|expecting`
  - 못 알아들었을 때: What do you think of the offer? ↳ 제안 어떻게 생각하세요?
- **인사 담당자:** I see. What were you expecting?  
  ↳ 그렇군요. 얼마를 생각하셨어요?
- **나 (합격자)** — 지시: 6천만 원 정도를 원한다고 말하세요.  `미션: 희망 연봉 말하기`  `패턴: I'm looking for a salary of ~`
  - 모범답: I'm looking for a salary of around sixty million won.
  - 모범답: Around sixty million won.
  - 필수표현(정규식): `sixty|60` / `million|salary|around|about`
  - 못 알아들었을 때: What salary did you have in mind? ↳ 어느 정도 생각하셨어요?
- **[갈림길 A]**
  - **인사 담당자:** That's a bit high. We could do fifty-five.  
    ↳ 조금 높네요. 5천 5백까지는 가능해요.
  - **나 (합격자)** — 지시: 대신 6개월 후에 연봉을 다시 검토할 수 있는지 물어보세요.  `미션: 조정 요청하기`  `패턴: Would it be possible to ~?`
    - 모범답: Would it be possible to review it again in six months?
    - 모범답: Could we revisit the salary in six months?
    - 필수표현(정규식): `six months|6 months|review|revisit` / `possible|could|can|would`
    - 못 알아들었을 때: Is that okay with you? ↳ 괜찮으시겠어요?
- **[갈림길 B]**
  - **인사 담당자:** Our budget is fixed, I'm afraid.  
    ↳ 예산이 정해져 있어서요.
  - **나 (합격자)** — 지시: 그럼 입사 보너스를 받을 수 있는지 물어보세요.  `미션: 조정 요청하기`  `패턴: Would it be possible to ~?`
    - 모범답: Then would it be possible to get a signing bonus?
    - 모범답: Could you offer a signing bonus instead?
    - 필수표현(정규식): `bonus|signing` / `possible|could|can|would`
    - 못 알아들었을 때: So what would you like to do? ↳ 그럼 어떻게 하시겠어요?
- **인사 담당자:** Let me check with my manager and call you back.  
  ↳ 팀장님과 확인하고 다시 전화드릴게요.
- **나 (합격자)** — 지시: 고맙다고 하고 연락을 기다리겠다고 하세요.  `패턴: I look forward to ~`
  - 모범답: Thank you. I look forward to hearing from you.
  - 모범답: Thanks, I'll wait for your call.
  - 필수표현(정규식): `thank|thanks|look forward|wait|hear` / ``
  - 못 알아들었을 때: Is that all right? ↳ 괜찮으세요?

### 상사에게 피드백·승진 상담 — `car-feedback`

- 상황: 1:1 면담에서 피드백을 요청하고 승진 이야기를 꺼내세요.
- 역할: 나 = 팀원 / 상대 = 팀장 레이첼
- 미션: 면담 주제 꺼내기 → 피드백 요청하기 → 승진 조건 묻기
- 패턴: `I'd like to discuss ~` · `I'd like to get feedback on ~` · `What would I need to ~?`

- *(장면)* 월간 1:1 면담 시간이에요.
- **팀장 레이첼:** So, what would you like to talk about today?  
  ↳ 오늘은 무슨 이야기를 하고 싶어요?
- **나 (팀원)** — 지시: 제 커리어 방향에 대해 이야기하고 싶다고 말하세요.  `미션: 면담 주제 꺼내기`  `패턴: I'd like to discuss ~`
  - 모범답: I'd like to discuss my career path.
  - 모범답: I'd like to talk about my future here.
  - 필수표현(정규식): `discuss|talk` / `career|future|growth|role`
  - 못 알아들었을 때: What's on your mind? ↳ 무슨 생각 하고 있어요?
- **팀장 레이첼:** Sure. Where would you like to start?  
  ↳ 좋아요. 어디서부터 시작할까요?
- **나 (팀원)** — 지시: 이번 분기 제 성과에 대한 피드백을 받고 싶다고 하세요.  `미션: 피드백 요청하기`  `패턴: I'd like to get feedback on ~`
  - 모범답: I'd like to get feedback on my performance this quarter.
  - 모범답: Could you give me some feedback on my work?
  - 필수표현(정규식): `feedback|how am i doing|how i'm doing|how i did` / `performance|quarter|work|project`
  - 못 알아들었을 때: What do you want to know? ↳ 뭐가 알고 싶어요?
- **[갈림길 A]**
  - **팀장 레이첼:** You've done great work, especially on the app launch.  
    ↳ 아주 잘했어요. 특히 앱 출시 때요.
  - **나 (팀원)** — 지시: 감사하다고 하고, 승진하려면 무엇을 해야 하는지 물어보세요.  `미션: 승진 조건 묻기`  `패턴: What would I need to ~?`
    - 모범답: Thank you. What would I need to do to get promoted?
    - 모범답: Thanks. How can I move to the next level?
    - 필수표현(정규식): `promot|next level|senior` / `what|how|need`
    - 못 알아들었을 때: Do you have any questions? ↳ 질문 있어요?
- **[갈림길 B]**
  - **팀장 레이첼:** Your work is good, but you could speak up more in meetings.  
    ↳ 일은 잘하는데 회의에서 의견을 더 말하면 좋겠어요.
  - **나 (팀원)** — 지시: 노력하겠다고 하고, 승진하려면 그 밖에 무엇이 필요한지 물어보세요.  `미션: 승진 조건 묻기`  `패턴: What would I need to ~?`
    - 모범답: I'll work on that. What else would I need to do to get promoted?
    - 모범답: Got it. What would I need to do for a promotion?
    - 필수표현(정규식): `promot|next level|senior` / `what|how|need|else`
    - 못 알아들었을 때: Anything else you'd like to ask? ↳ 또 묻고 싶은 거 있어요?
- **팀장 레이첼:** Let's set some clear goals together for next quarter.  
  ↳ 다음 분기 목표를 같이 분명하게 세워 봐요.
