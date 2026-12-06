class Student:
    def __init__(self, name, korean, english, math, science):
        self.name = name
        self.korean = korean
        self.english = english
        self.math = math
        self.science = science

    # 학생 한명의 총점을 리턴하는 함수 : student_get_sum(student)
    def student_get_sum(self):
        get_sum = self.korean + self.english + self.math + self.science
        return get_sum

    # 학생 한명의 평균을 리턴하는 함수 : student_get_average(student)
    def student_get_average(self):
        get_average = (self.korean + self.english + self.math + self.science)/4
        return get_average
    
    # 학생 한명의 점수을 리턴하는 함수 : student_to_string(student)
    def student_to_string(self):
        return "{}\t{}\t{}".format(self.name, self.student_get_sum(), self.student_get_average())
    
student = Student("초아", 100, 100, 100, 100)   # Student() : 생성자
students = [Student("초아", 100, 100, 100, 100), Student("이재서", 90, 80, 100, 50), Student("유재하", 90, 80, 100, 50), Student("김광석", 90, 80, 100, 50), Student("차은우", 90, 80, 100, 50), Student("아현", 90, 80, 100, 50)]   # 객체 6개 생성

"""
class 클래스이름:
    def __init__(self, 추가적인 매개변수): pass   # 변수 초기화 / 저장공간을 할당해서 변수에 값 저장
    # self의 정체 : dict -> {"name": "이재서", "korean": 90, "english": 90, "math": 100, "science": 80}
    # self.name, self.korean 등 -> self는 식별자
"""


# 학생명단(성적표) 출력하세요
print("이름", "총점", "평균", sep="\t")
for student in students:
    print(student.student_to_string())
