class Student:
    def __init__(self, name, korean, english, math, science):
        self.name = name
        self.korean = korean
        self.english = english
        self.math = math
        self.science = science

student = Student("초아", 100, 100, 100, 100)   # Student() : 생성자
students = [Student("초아", 100, 100, 100, 100), Student("이재서", 90, 80, 100, 50), Student("유재하", 90, 80, 100, 50), Student("김광석", 90, 80, 100, 50), Student("차은우", 90, 80, 100, 50), Student("아현", 90, 80, 100, 50)]   # 객체 6개 생성

"""
class 클래스이름:
    def __init__(self, 추가적인 매개변수): pass   # 변수 초기화 / 저장공간을 할당해서 변수에 값 저장
    # self의 정체 : dict -> {"name": "이재서", "korean": 90, "english": 90, "math": 100, "science": 80}
    # self.name, self.korean 등 -> self는 식별자
"""


students[0].name
students[0].korean
students[0].english
students[0].math
students[0].science
