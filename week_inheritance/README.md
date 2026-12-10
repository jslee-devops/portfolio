# 상속

> 공통 로직을 부모 클래스에 모으고, 자식 클래스는 오버라이딩으로 다른 점만 작성하기

학습 과정과 실수 기록은 [STUDY.md](STUDY.md)에 있습니다.

## 문제 정의

AI 클라이언트 클래스를 서비스마다 따로 만들면 키 저장·마스킹·호출 횟수 코드가 클래스마다 똑같이 반복되어, 규칙 하나를 바꿀 때 여러 곳을 고쳐야 합니다.
게임 캐릭터·몬스터처럼 종류가 많은 객체도 이름·HP·공격 같은 공통 부분을 매번 다시 쓰게 됩니다.

## 해결

- 공통 코드를 부모 `ApiClient`로 옮기고, `OpenAIClient`·`GeminiClient`는 `super().__init__()`으로 서비스명만 고정한 뒤 `ask()`만 **오버라이딩**했습니다.
- 부모 `ChatBot.say()`는 한 번만 작성하고, 자식(`TranslateBot`, `SummaryBot`)은 protected 메서드 `_reply()`만 바꿔 서로 다른 응답을 내게 했습니다.
- 자식이 써야 하는 값은 protected(`_call_count`), 숨겨야 하는 값은 private(`__api_key`)으로 나눴습니다.
- RPG 과제에서는 "~이다"는 **상속**(`Warrior` → `Character` → `GameObject`), "~를 가진다"는 **포함**(HP·무기·레벨·인벤토리)으로 나눠 설계했습니다.

## 설계도

실습 2 (AI 클라이언트)와 RPG 과제의 구조입니다.

```mermaid
classDiagram
    class ApiClient {
        +service_name
        -__api_key
        #_call_count
        +get_masked_key()
        +ask(prompt)
        +get_call_count()
    }
    class OpenAIClient {
        +model
        +ask(prompt)
    }
    class GeminiClient {
        +ask(prompt)
    }
    ApiClient <|-- OpenAIClient
    ApiClient <|-- GeminiClient

    class GameObject {
        +name
    }
    class Character {
        +hp : HP
        +weapon : Weapon
        +level : Level
        +inventory : Inventory
        +attack(target) list
        +equip(name) bool
        +upgrade_weapon() bool
    }
    class Monster {
        +hp : HP
        +element : Element
        +exp_reward
        +drop
    }
    class Item {
        +name
    }
    class Weapon {
        +power
        +element : Element
        +enhance
        +upgrade()
    }
    GameObject <|-- Character
    GameObject <|-- Monster
    Character <|-- Warrior
    Monster <|-- Slime
    Monster <|-- Golem
    Monster <|-- Dragon
    Item <|-- Weapon
    Character *-- HP
    Character *-- Level
    Character *-- Inventory
    Character o-- Weapon
    Monster *-- HP
    Monster o-- Element
    Weapon o-- Element
    Inventory o-- Item
```

## 정량 성과

| 항목 | 결과 |
|---|---|
| 파일 | 실습 노트북 1개 + RPG 과제 1개 |
| 노트북 실습 과제 | 3개 모두 테스트 코드의 기대값과 같은 출력 (GPT 호출수 2, Gemini 호출수 1, 번역봇 기록 2개·요약봇 1개) |
| 노트북 추가 문제 | 3개 작성 (게임 오브젝트 계층, 부품 구성, IS-A/HAS-A 판단) |
| RPG 과제 | 클래스 13개 (상속 관계 7개), 실행 결과 `5턴 만에 보스 처치! Lv.4, EXP 50` |
| 퀴즈 | 5문제 중 4문제 정답, 1문제 부분 정답 (출력 예측 Q5는 5줄 모두 정답) |
| 스스로 찾은 문제점 | 7건 → [STUDY.md](STUDY.md#2-막혔던-곳과-실수) |

## 기술 스택

Python 3.11, Jupyter Notebook

## 파일 구성

| 파일 | 내용 |
|---|---|
| `상속_실습.ipynb` | 상속·오버라이딩·`super()`·MRO 실습, 추가 문제 3개 |
| `과제(상속)_레드 드래곤 토벌 RPG.py` | 상속 + 포함으로 만든 RPG 전투 (속성 상성, 레벨 업, 드롭, 강화, 보스전) |
| `STUDY.md` | 학습 노트: 배운 개념, 실수와 원인, 퀴즈 기록 |

## 실행 방법

```bash
python "과제(상속)_레드 드래곤 토벌 RPG.py"
```

속성 상성 확인(`2.0 0.5 1.0`), 레벨 업 확인, 슬라임·골렘 사냥 로그, 무기 교체·강화, 보스전 결과 순서로 출력됩니다.
실습 노트북은 `jupyter notebook`으로 열어 위에서부터 실행합니다.
