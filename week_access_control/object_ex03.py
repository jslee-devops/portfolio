# 딕셔너리를 리턴하는 함수를 선언

# create_student = __init__ 생성자 역할 
def create_student(name, korean, english, math, science):
    return {
        "name": name,
        "korean": korean,
        "english": english,
        "math": math,
        "science": science,
    }

students = [create_student("이재서", 90, 80, 100, 50), 
            create_student("유재하", 90, 80, 100, 50), 
            create_student("김광석", 90, 80, 100, 50), 
            create_student("차은우", 90, 80, 100, 50), 
            create_student("아현", 90, 80, 100, 50),
            ]

# 학생을 처리하는 함수 3개를 구현하세요
# 학생 한명의 총점을 리턴하는 함수 : student_get_sum(student)
def student_get_sum(student):
    get_sum = student['korean'] + student['english'] + student['math'] + student['science']
    return get_sum

# 학생 한명의 평균을 리턴하는 함수 : student_get_average(student)
def student_get_average(student):
    get_average = (student['korean'] + student['english'] + student['math'] + student['science'])/4
    return get_average

# 학생 한명의 점수을 리턴하는 함수 : student_to_string(student)
def student_to_string(student):
    return "{}\t{}\t{}".format(student["name"], student_get_sum(student), student_get_average(student))


# 학생명단(성적표) 출력하세요
print("이름", "총점", "평균", sep="\t")
for student in students:
    print(student_to_string(student))