# 학생 리스트(Students)를 선언해 주세요. 5명의 학생정보를 아래 속성으로 저장하세요
# 학생은 이름(name), 국어(korean), 영어(english), 수학(math), 과학(science) 속성을 갖는다

class Students:
    def __init__(self, name, korean, english, math, science):
        self.name = name
        self.korean = korean
        self.english = english
        self.math = math
        self.science = science
    
    def __del__(self):
        print(f"학생 {self.name}이 삭제되었습니다")
        
        

students = [
    {"name": "이재서", "korean": 90, "english": 90, "math": 100, "science": 80},
    {"name": "유재하", "korean": 80, "english": 50, "math": 80, "science": 70},
    {"name": "김광석", "korean": 70, "english": 60, "math": 50, "science": 50},
    {"name": "차은우", "korean": 100, "english": 80, "math": 80, "science": 60},
    {"name": "아현", "korean": 80, "english": 100, "math": 40, "science": 80},
    ]


# 학생명단(성적표)을 출력하세요
for s in range(len(students)):
    print(f"이름: {students[s]['name']}")
    print(f"국어: {students[s]['korean']}")
    print(f"영어: {students[s]['english']}")
    print(f"수학: {students[s]['math']}")
    print(f"과학: {students[s]['science']}")
    # 점수의 총합과 평균을 구하세요.
    print(f"총점: {students[s]['korean'] + students[s]['english'] + students[s]['math'] + students[s]['science']}")
    print(f"평균성적: {(students[s]['korean'] + students[s]['english'] + students[s]['math'] + students[s]['science'])/4}")
