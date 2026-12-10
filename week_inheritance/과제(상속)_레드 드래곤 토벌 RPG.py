# 🗺️ 퀘스트 1. 세계의 기초 만들기 (상속)
class GameObject:
    def __init__(self, name):
        self.name = name


# HP 클래스
class HP:
    def __init__(self, max_hp):
        self.current = max_hp
        self.max_hp = max_hp

    def damage(self, amount):
        if amount > 0:
            self.current = max(0, self.current - amount)

    def heal_full(self):
        self.current = self.max_hp

    def is_alive(self):
        if self.current > 0:
            return True
        else:
            return False

class Item:
    def __init__(self, name):
        self.name = name



# 몬스터 클래스
class Monster(GameObject):
    def __init__(self, name, hp, element, exp_reward, drop=None):
        super().__init__(name)
        self.hp = hp
        self.element = element
        self.exp_reward = exp_reward
        self.drop = drop

class Slime(Monster):
    def __init__(self):
        super().__init__(
            name = "슬라임",
            hp = HP(40),
            element = Element("풀"),
            exp_reward = 60,
            drop = Weapon("물의 창", 25, Element("물"))
        )

class Golem(Monster):
    def __init__(self):
        super().__init__(
            name = "골렘",
            hp = HP(120),
            element = Element("풀"),
            exp_reward = 90,
            drop = Item("강화석")
        )


class Dragon(Monster):
    def __init__(self):
        super().__init__(
            name = "레드 드래곤",
            hp = HP(300),
            element = Element("불"),
            exp_reward = 500,
            drop = None
        )
        self.grade = "보스"






# ⭐ 퀘스트 2. 재미 요소 ① 속성 상성
class Element:
    def __init__(self, name):
        self.name = name

    def multiplier(self, target):
        if self.name == "불":
            if target.name == "풀":
                return 2.0
            elif target.name == "물":
                return 0.5
            elif target.name == "불":
                return 1.0

        if self.name == "풀":
            if target.name == "풀":
                return 1.0
            elif target.name == "물":
                return 2.0
            elif target.name == "불":
                return 0.5

        if self.name == "물":
            if target.name == "풀":
                return 0.5
            elif target.name == "물":
                return 1.0
            elif target.name == "불":
                return 2.0


class Weapon(Item):
    def __init__(self, name, power, element, enhance=0):
        super().__init__(name)
        self.power = power
        self.element = element
        self.enhance = enhance

    def upgrade(self):
        self.power += 5
        self.enhance += 1

    def __str__(self):
        prefix = f"+{self.enhance} " if self.enhance > 0 else ""
        return f"{prefix}{self.name}[{self.element.name}]"




# ⭐ 퀘스트 3. 재미 요소 ② 레벨 업
class Level:
    def __init__(self, level=1, exp=0):
        self.level = level
        self.exp = exp

    def need(self):
        return self.level * 100

    def gain(self, amount):
        self.exp += amount
        ups = 0   # 오른 레벨 수
        while self.exp >= self.need():    # 반복 조건 : 얻은 경험치 >= 레벨업 필요 경험치  ->  반복 끝남 : 얻은 경험치 < 레벨업 필요 경험치
            self.exp -= self.need()     # 레벨업 필요 경험치만큼 빼고
            self.level += 1
            ups += 1      # 레벨은 1 올린다

        return ups
        # ups : 오른 레벨 수



# 🎒 퀘스트 4. 재미 요소 ③ 드롭 · 장비 교체 · 강화
class Inventory:
    def __init__(self, capacity):
        self.capacity = capacity
        self.items = []

    def add(self, item):
        if len(self.items) >= self.capacity:   # Character 클래스에서 : Inventory(5)로 설정 : 아이템 개수 >= 5(capacity) -> False
            return False
        self.items.append(item)
        return True

    def take(self, name):
        for i in self.items:    # i : Item 객체 -> __init__에 name 파라미터 1개
            if i.name == name:
                self.items.remove(i)
                return i
        return None



# 캐릭터
class Character(GameObject):
    def __init__(self, name, hp, weapon, level):
        super().__init__(name)
        self.hp = hp
        self.weapon = weapon
        self.level = level
        self.inventory = Inventory(5)     # 5칸 인벤토리 -> 디폴트 값은 __init__ 변수로 넣지 않음!

    def attack(self, target):
        log = []
        mult = self.weapon.element.multiplier(target.element)
        dmg = int(self.weapon.power * mult)
        target.hp.damage(dmg)
        log.append(f"{self.name}의 {self.weapon} 공격! {target.name}에게 {dmg} 피해 (x{mult})")

        if not target.hp.is_alive():           # 처치했나?
            log.append(f"{target.name} 처치! EXP +{target.exp_reward}")
            ups = self.level.gain(target.exp_reward)       # 경험치 → 레벨업 횟수
            if ups > 0:                                    # 레벨 업!
                self.hp.max_hp += 20 * ups                        # hp.max_hp += 20 * ups
                self.hp.heal_full()
                log.append(f"레벨 업! Lv.{self.level.level} (최대 HP {self.hp.max_hp})")
            if target.drop is not None and self.inventory.add(target.drop):                    # 아이템 드롭
                log.append(f"'{target.drop.name}' 획득!")
        # 아니오(살아 있음)면 아무것도 안 함 → 다음 턴은 호출한 쪽 while이 담당
        return log

    def equip(self, name):
        new = self.inventory.take(name)
        if isinstance(new, Weapon):
            self.inventory.add(self.weapon)            # 기존 무기를 인벤토리에 넣고
            self.weapon = new                             # self.weapon을 new로 교체
            return True
        if new is not None:
            self.inventory.add(new)
        return False

    def upgrade_weapon(self):
        if self.inventory.take("강화석") is not None:
            self.weapon.upgrade()
            return True
        return False


# Warrior 캐릭터 클래스
class Warrior(Character):
    def __init__(self, name):
        super().__init__(
            name = name,
            hp = HP(150),
            weapon = Weapon("화염검", 30, Element("불")),
            level = Level(),
        )





# 확인 코드 1번
fire = Element("불")
print(fire.multiplier(Element("풀")), fire.multiplier(Element("물")), fire.multiplier(Element("불")))




# 확인 코드 2번
lv = Level()
print(lv.gain(150), lv.level, lv.exp)
print(lv.gain(500), lv.level, lv.exp)



# 🏆 퀘스트 5. 최종 보스 레이드
hero = Warrior("아서")

# 1) 슬라임 사냥
for line in hero.attack(Slime()):
    print(line)
print([i.name for i in hero.inventory.items])
print("---")

# 2) 골렘 사냥 (쓰러질 때까지 공격)
golem = Golem()
while golem.hp.is_alive():
    for line in hero.attack(golem):
        print(line)
print("---")

# 3) 보스전 준비: 무기 교체 + 강화
print(hero.equip("물의 창"), hero.weapon, [i.name for i in hero.inventory.items])
print(hero.upgrade_weapon(), hero.weapon, hero.weapon.power)
print("---")

# 4) 보스전
boss = Dragon()
turn = 0
while boss.hp.is_alive():
    turn += 1
    hero.attack(boss)
print(f"{turn}턴 만에 보스 처치! Lv.{hero.level.level}, EXP {hero.level.exp}")


