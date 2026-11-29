# 동료 움직임 그림 만들기

지금 동료는 서 있는 그림 한 장뿐이라 공격할 때 몸을 휘게만 해요. 운빨존많겜처럼 보이려면 동료마다 그림이 두 장 더 있으면 돼요.

- `<id>_wind.png` 치기 직전, 뒤로 젖히거나 팔을 드는 순간
- `<id>_atk.png` 치는 순간, 팔이나 무기가 앞으로 나간 모습

게임은 공격할 때 서 있기 → 젖히기 → 치기 → 서 있기 순서로 바꿔 보여 줘요. 두 장 중 치기 한 장만 있어도 돼요.

## 만드는 법

1. 이미지 AI(Gemini, ChatGPT 이미지 등)에 `reference/<id>.png` 서 있는 그림을 같이 올려요. 그림을 같이 줘야 같은 캐릭터로 나와요.
2. 아래 공통 문장 + 그 동료의 자세 문장을 붙여서 보내요.
3. 마음에 드는 걸 `<id>_wind.png`, `<id>_atk.png` 이름으로 저장해서 채팅에 올려 주세요. 배경 빼기, 크기 맞추기, 발 위치 맞추기는 `tools/add_frames.py`가 해요.

좋은 그림 고르는 기준
- 얼굴, 옷, 색, 소품이 서 있는 그림과 같아야 해요
- 몸 전체가 잘리지 않고 다 나와야 해요
- 서 있는 그림과 같은 방향을 봐야 해요
- 배경은 단색 자홍(#FF00FF)이어야 해요. 그림자나 바닥, 글자가 없어야 해요

## 공통 문장 (매번 앞에 붙이기)

```
Use the attached picture as the exact character reference. Draw the SAME character in the SAME art style:
same face, same outfit, same colors, same props, same proportions, same thick dark outline, chibi game sprite.
Full body, nothing cropped, facing the same direction as the reference.
Plain flat solid magenta background (#FF00FF). No ground, no shadow, no text, no effects, no motion lines.
Pose:
```

## 동료별 자세

| id | 이름 | wind (젖히기) | atk (치기) |
|---|---|---|---|
| halmi | 할미 | pulling her arm back behind her shoulder, holding a ball of yarn, leaning back a little | throwing the ball of yarn forward, arm stretched out in front, leaning forward |
| kkwaenggwari | 꽹과리 | raising the small mallet high above the small brass gong | striking the gong hard, mallet down on the gong, body bent forward |
| sapsal | 삽살개 | crouching low with front legs bent, ready to leap, ears back | mid-leap lunging forward, mouth wide open, front paws reaching out |
| dolhareubang | 돌하르방 | (stone statue) tilted back slightly | tilted forward slightly, as if bumping forward |
| sugun | 수군 궁수 | drawing the bow string all the way back, arrow aimed forward | (이미 있음) |
| yangban | 양반 | fan raised behind the head, coins in the other hand | flinging coins forward with a flick of the open fan, laughing |
| janggu | 장구 | both drum sticks raised high above the hourglass drum | both sticks striking the drum at once, body bouncing down |
| jangseung | 장승 | (wooden totem) leaning back, mouth closed tighter | leaning forward with the mouth open in a big shout |
| bobusang | 보부상 | reaching into the cloth bag, A-frame still on the back | tossing a coin forward with one hand, cheerful |
| singijeon | 신기전 화차 | crouching to light the fuse with a small torch | arms thrown up as rockets launch, leaning back from the blast |
| seonbi | 선비 | brush raised behind, book held to the chest | flicking the brush forward, ink splash arc in front |
| gaksi | 각시 | hands gathered together at the chest, eyes closed | both arms stretched forward with palms out, sleeves flowing |
| sansin | 산신령 | staff raised high overhead, beard blowing | staff slammed down forward, leaning in |
| mudang | 무당 | bells and fan raised high, spinning | shaking the bells forward toward the enemy, skirt swirling |
| gwakjaewoo | 곽재우 | sword drawn back over the shoulder, crouched, red robe flaring | big forward slash, sword extended, lunging step |
| bangsangsi | 방상시 | spear pulled back, shield forward | spear thrust straight forward, full lunge |
| haetae | 해태 | (stone beast) crouched low, head down | lunging forward, mouth open |
| yisunsin | 이순신 | sword raised high to give an order | sword pointed straight forward, commanding |
| euljimundeok | 을지문덕 | spear raised, other arm drawn back | sweeping the arm forward as if sending a wave |

돌하르방, 장승, 해태는 돌과 나무라서 그림이 없어도 통째로 기우는 걸로 괜찮아요.

## 받아서 넣는 법 (Claude가 해요)

```
python3 tools/add_frames.py halmi_wind.png halmi_atk.png --preview /tmp/check.png
python3 tools/add_frames.py halmi_atk.png --scale halmi_atk=1.12   # 팔을 들어 키가 커진 자세는 비율을 따로 줘요
python3 tools/build.py
```
