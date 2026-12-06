# 딕셔너리를 리턴하는 함수를 선언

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