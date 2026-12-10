# Employee, Salary, WorkHistory 클래스 정의

# Employee 클래스
class Employee:
    # 속성 목록 : name dept salary(Salary 객체 참조)
    def __init__(self, name, dept, salary):   # -> 여기서 history로 받을 필요 없음 (add_history로 경력 데이터 받기 때문)
        self.name = name
        self.dept = dept
        self.salary = salary    # salary : Salary() 클래스로 만들어진 객체
        self.histories = []     # WorkHistory 객체 담을 리스트

    # 메서드 목록
    def add_history(self, history):
        self.histories.append(history)
        
    def get_career(self):
        total = 0
        for h in self.histories:
            total += h.get_years()
        return total
    
    def to_string(self):
    # self.salary.get_total() : self의 salary 속성(Salary() 객체)의 get_total() 메서드 실행!!
    # self.salary.get_tax() : self의 salary 속성(Salary() 객체)의 get_tax() 메서드 실행!!
    # self.salary.get_net() : self의 salary 속성(Salary() 객체)의 get_net() 메서드 실행!!
        return "{}\t{}\t{}년\t{}\t{}\t{}".format(self.name, self.dept, self.get_career(), self.salary.get_total(), self.salary.get_tax(), self.salary.get_net())
        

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
    

    
class WorkHistory:
    def __init__(self, company, position, start_year, end_year):
        self.company = company
        self.position = position
        self.start_year = start_year
        self.end_year = end_year
    
    def get_years(self):
        work_years = self.end_year - self.start_year
        return work_years
    
    # to_string 메소드 오버라이딩
    def to_string(self):
        return "{}\t{}\t{}\t{}\t{}".format(
            self.company, self.position,self.start_year,
            self.end_year, self.get_years()
        )



# 사원 생성
kimminsu = Employee("김민수", "개발팀", Salary(300, 50, 20))
leejieun = Employee("이지은", "인사팀", Salary(320, 40, 30))    # 신입
parkjunho = Employee("박준호", "영업팀", Salary(280, 60, 10))
choiseoyeon = Employee("최서연", "개발팀", Salary(350, 30, 25))
handoyoon = Employee("한도윤", "마케팅팀", Salary(300, 70, 15))


# 경력 데이터 추가
kimminsu.add_history(WorkHistory("넥슨", "사원", 2015, 2018))
kimminsu.add_history(WorkHistory("네오위즈", "대리", 2018, 2022))
parkjunho.add_history(WorkHistory("네오위즈", "대리", 2018, 2022))
choiseoyeon.add_history(WorkHistory("네오위즈", "대리", 2018, 2022))
choiseoyeon.add_history(WorkHistory("네오위즈", "과장", 2022, 2024))
choiseoyeon.add_history(WorkHistory("네오위즈", "부장", 2024, 2029))
handoyoon.add_history(WorkHistory("네오위즈", "대리", 2018, 2021))


employees = [kimminsu, leejieun, parkjunho, choiseoyeon, handoyoon]


# 
print("="*70)
print("이름", "부서", "경력", "총액", "세금", "실수령액", sep="\t")
for e in employees:
    print(e.to_string())


# 근무이력
print()
print("="*70)
print("\t 근 무 이 력")
for emp in employees:
    print("[{}] 총 경력 {}년".format(emp.name, emp.get_career()))
    if len(emp.histories) == 0:
        print("이력 없음(신입)")
    for h in emp.histories:
        print(" " + h.to_string())

