# 동료 그림 새로 뽑기 (그림체 통일 + 부위별로 움직이기)

지금 동료는 그림 한 장을 통째로 휘게 해서 움직여요. 이번에는 머리, 몸, 앞팔, 뒷팔을 따로 받아요.
게임에는 원래 부위를 따로 움직이는 장치가 있어서, 부위만 오면 숨 쉬기, 팔 흔들기, 고개 끄덕이기, 휘두르기가 자연스럽게 나와요.

그림체는 하회마을 배경이랑 맞춰요. 같은 굵은 갈색 외곽선, 같은 따뜻한 색감이라 마당에 서 있을 때 따로 놀지 않아요.

## 순서

**먼저 할미 하나만** 끝까지 해 보고, 게임에서 움직이는 걸 확인한 다음 나머지를 뽑아요.

### 1단계 전신 그림 (그림체 맞추기)

이미지 AI에 세 장을 같이 올려요.
- `style_ref.png` 배경 그림 (그림체 기준)
- `reference/<id>.png` 지금 동료 그림 (누구인지 기준)

```
Redraw the character from the second image in the exact art style of the first image:
same thick dark brown outlines, same flat warm colors with soft two-tone shading, same hand-drawn cartoon look.
Cute chibi proportions, head about 1/3 of the body height. Full body, standing, 3/4 view facing right.
Arms hanging slightly away from the body so they do not cover the torso.
Plain flat solid magenta background (#FF00FF). No ground, no shadow, no text.
Character: <아래 표의 설명>
```

마음에 들면 `<id>_full.png`로 저장해요. 열아홉 명 다 이 단계를 먼저 해서 그림체가 서로 비슷한지 한눈에 보고 가도 좋아요.

### 2단계 부위 나누기

1단계 그림이랑 `parts_layout.png`를 같이 올려요.

```
Split the character in the first image into separate parts for cut-out animation, laid out like the second image.
Same character, same style, same scale as the first image.
- HEAD alone, with a short neck stub.
- BODY + LEGS with NO head and NO arms. Paint the shoulders and the torso fully where the arms used to cover them.
- FRONT ARM alone, hanging straight down, the hand holding the item.
- BACK ARM alone, hanging straight down.
- PROP alone only if the character has an item that is not held in a hand.
Parts must not touch each other. Plain flat solid magenta background (#FF00FF). No boxes, no labels, no text, no shadow.
```

`<id>_parts.png`로 저장해요. 전신 그림이랑 부위 그림 둘 다 올려 주면 제가 잘라서 어깨, 목 위치를 맞추고 게임에 넣어요.

좋은 부위 그림 고르는 기준
- 몸통에 팔이 붙어 있으면 안 돼요 (팔 떼어낸 자리가 비어 있으면 안 되고 옷이 채워져 있어야 해요)
- 머리, 몸, 팔 크기가 전신 그림이랑 같아야 해요
- 부위끼리 서로 닿으면 안 돼요

## 동료 설명

| id | 이름 | Character |
|---|---|---|
| halmi | 할미 | a kind old Korean grandmother in a white hanbok, grey hair in a bun, holding a ball of yarn |
| kkwaenggwari | 꽹과리 | a young farmer-band player in white with a red and blue sash, small brass gong and mallet |
| sapsal | 삽살개 | a shaggy golden Korean sapsal dog with long fur covering the eyes (no arms, send only the full picture) |
| dolhareubang | 돌하르방 | a Jeju stone grandfather statue, dark porous stone (statue, send only the full picture) |
| sugun | 수군 궁수 | a Joseon navy archer in a dark blue uniform and black hat, holding a bow |
| yangban | 양반 | a smug nobleman in a white robe and tall black gat hat, folding fan in one hand |
| janggu | 장구 | a drummer in a white hanbok with an hourglass janggu drum at the waist, two sticks |
| jangseung | 장승 | a carved wooden village guardian totem with a grinning face (totem, send only the full picture) |
| bobusang | 보부상 | a cheerful travelling peddler with a wooden A frame pack on the back and a cloth bag |
| singijeon | 신기전 화차 | a soldier beside a small wooden rocket cart |
| seonbi | 선비 | a young scholar in a light blue robe and black gat, brush in one hand, book in the other |
| gaksi | 각시 | a young bride in a green and red hanbok with a jokduri headpiece, long sleeves |
| sansin | 산신령 | a mountain spirit grandfather with a long white beard and a gnarled wooden staff |
| mudang | 무당 | a shaman in a red and blue robe and hat, a bell rattle in one hand, a fan in the other |
| gwakjaewoo | 곽재우 | the red robed righteous army general with a sword |
| bangsangsi | 방상시 | a four eyed gold masked exorcist in red and black with a spear and shield |
| haetae | 해태 | a stone haetae guardian beast (statue, send only the full picture) |
| yisunsin | 이순신 | Admiral Yi in dark armor and helmet with a long sword |
| euljimundeok | 을지문덕 | the Goguryeo general in red armor with a spear |

돌하르방, 장승, 해태, 삽살개는 팔이 없거나 돌이라서 전신 그림 한 장이면 돼요. 통째로 움직여도 자연스러워요.
