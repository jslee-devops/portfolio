# Employee, Salary 클래스 정의

# Employee 클래스 : 사원정보 + Salary 객체를 속성으로 가진다. (has-a 관계)
class Employee:
    # 속성 목록 : name dept salary(Salary 객체 참조)
    def __init__(self, name, dept, salary):
        self.name = name
        self.dept = dept
        self.salary = salary    # salary : Salary() 클래스로 만들어진 객체


    # 메서드 목록 : to_string()
    def to_string(self):
    # self.salary.get_total() : self의 salary 속성(Salary() 객체)의 get_total() 메서드 실행!!
    # self.salary.get_tax() : self의 salary 속성(Salary() 객체)의 get_tax() 메서드 실행!!
    # self.salary.get_net() : self의 salary 속성(Salary() 객체)의 get_net() 메서드 실행!!
        return "{}\t{}\t{}\t{}\t{}".format(self.name, self.dept, self.salary.get_total(), self.salary.get_tax(), self.salary.get_net())
        



# Salary 클래스 : 급여 계산만 담당 (-> Employee 클래스에 꽂아넣으면 됨. 어떻게?)
class Salary:
    def __init__(self, base_pay, bonus, overtime):
    # 속성 목록 : base_pay bonus overtime
        self.base_pay = base_pay
        self.bonus = bonus
        self.overtime = overtime

    # 메서드 목록 : to_string(), get_net(), get_tax(), get_total()
    def get_total(self):
        pay = self.base_pay + self.bonus + self.overtime
        return pay
        
    def get_tax(self):
        tax = self.get_total()*0.1
        return tax
    
    def get_net(self):
        net = self.get_total() - self.get_tax()
        return net
    

employees = [
    Employee("김민수", "개발팀", Salary(300, 50, 20)),
    Employee("이지은", "인사팀", Salary(320, 40, 30)),
    Employee("박준호", "영업팀", Salary(280, 60, 10)),
    Employee("최서연", "개발팀", Salary(350, 30, 25)),
    Employee("한도윤", "마케팅팀", Salary(300, 70, 15)),
]


# 출력
print("이름", "부서", "총액", "세금", "실수령액", sep="\t")
for e in employees:
    print(e.to_string())