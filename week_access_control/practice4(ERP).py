# Company, Department, Employee, Salary, WorkHistory 클래스 정의


# Company 클래스
class Company:
    def __init__(self, name):
        self.name = name
        self.departments = []
    
    def add_department(self, dept):
        self.departments.append(dept)
        
    def get_employee_count(self):
        total = 0
        for dept in self.departments:
            total += len(dept.employees)
        return total
    
    def get_payroll(self):
        dept_payroll = 0.0
        for d in self.departments:
            dept_payroll += d.get_payroll()
        return dept_payroll
        
    def print_report(self):
        for d in self.departments:
            d.print_members()
        print("{}\t{}명\t{}".format("블루웨이브 전체", self.get_employee_count(), self.get_payroll())) 


# Department 클래스
class Department:
    def __init__(self, name):
        self.name = name
        self.employees = []

    def add_employees(self, emp):
        if self.name == emp.dept and emp not in self.employees:
            self.employees.append(emp)

    def get_payroll(self):
        total_payroll = 0.0
        for emp in self.employees:
            total_payroll += emp.salary.get_total()
        return total_payroll

    def get_avg_career(self):
        if len(self.employees) == 0:
            return 0.0
        total_career = 0
        for emp in self.employees:
            total_career += emp.get_career()
        return total_career / len(self.employees)
        
    def print_members(self):
        print("{}\t{}명\t{}\t{}년".format(self.name, len(self.employees), self.get_payroll(), self.get_avg_career()))


# Employee 클래스
class Employee:
    # 속성 목록 : name dept salary(Salary 객체 참조)
    def __init__(self, name: str, dept=None, salary=0):   # -> 여기서 history로 받을 필요 없음 (add_history로 경력 데이터 받기 때문)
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
            total += int(h.get_years())
        return total
    
    def to_string(self):
    # self.salary.get_total() : self의 salary 속성(Salary() 객체)의 get_total() 메서드 실행!!
    # self.salary.get_tax() : self의 salary 속성(Salary() 객체)의 get_tax() 메서드 실행!!
    # self.salary.get_net() : self의 salary 속성(Salary() 객체)의 get_net() 메서드 실행!!
        return "{}\t{}년\t{}\t{}\t{}".format(self.name, self.get_career(), self.salary.get_total(), self.salary.get_tax(), self.salary.get_net())
        


# Salary 클래스 : 급여 계산만 담당 (-> Employee 클래스에 꽂아넣으면 됨. 어떻게?)
class Salary:
    def __init__(self, base_pay: int, bonus: int, overtime: int):
    # 0 이상 검사
        if (base_pay < 0 or bonus < 0 or overtime < 0):
            raise ValueError("base_pay, bonus, overtime은 0 이상이어야 합니다. 다시 입력해주세요.")
    
    # 속성 목록 : base_pay bonus overtime
        self.base_pay = base_pay
        self.bonus = bonus
        self.overtime = overtime

    # 메서드 목록 : to_string(), get_net(), get_tax(), get_total()
    def get_total(self):
        pay = int(self.base_pay + self.bonus + self.overtime)
        return pay
        
    def get_tax(self):
        tax = float(self.get_total()*0.1)
        return tax
    
    def get_net(self):
        net = float(self.get_total() - self.get_tax())
        return net
    

# WorkHistory 클래스
class WorkHistory:
    def __init__(self, company: str, position: str, start_year: int, end_year: int):
        self.company = company
        self.position = position
        self.start_year = start_year
        self.end_year = end_year
    
    def get_years(self):
        if self.end_year <= self.start_year:
            raise ValueError("입사년도가 퇴사년도보다 클 수 없습니다. 다시 확인해주세요.")
        else:
            work_years = int(self.end_year - self.start_year)
        return work_years
    
    # to_string 메소드 오버라이딩
    def to_string(self):
        return "{}\t{}\t{}\t{}\t{}".format(
            self.company, self.position,self.start_year,
            self.end_year, self.get_years()
        )





##################
#####입력데이터#####
##################

# 사원 생성
kimminsu = Employee("김민수", "개발팀", Salary(300, 50, 20))
choiseoyeon = Employee("최서연", "개발팀", Salary(350, 30, 25))
leejieun = Employee("이지은", "인사팀", Salary(320, 40, 30))    # 신입
parkjunho = Employee("박준호", "영업팀", Salary(280, 60, 10))
handoyoon = Employee("한도윤", "마케팅팀", Salary(300, 70, 15))


# 경력 데이터 추가
kimminsu.add_history(WorkHistory("네오소프트", "사원", 2015, 2018))
kimminsu.add_history(WorkHistory("한빛시스템", "대리", 2018, 2022))
choiseoyeon.add_history(WorkHistory("데이터랩", "연구원", 2012, 2016))
choiseoyeon.add_history(WorkHistory("클라우드원", "선임", 2016, 2020))
choiseoyeon.add_history(WorkHistory("넥스트AI", "책임", 2020, 2023))
leejieun.add_history(WorkHistory("그린HR", "사원", 2017, 2021))
handoyoon.add_history(WorkHistory("브랜드웍스", "사원", 2019, 2022))


# 사원 리스트 생성
employees = [kimminsu, leejieun, parkjunho, choiseoyeon, handoyoon]



# 부서 생성
company = Company("블루웨이브")
development = Department("개발팀")
hiring = Department("인사팀")
sales = Department("영업팀")
marketing = Department("마케팅팀")

departments = [development, hiring, sales, marketing]

# 회사에 부서 추가
for d in departments:
    company.add_department(d)



# 사원을 부서에 배정
for emp in employees:
    for d in company.departments:   # self.departments 리스트
        d.add_employees(emp)





##################
#####결과 출력#####
##################


# 부서별 통계
print()
print("="*70)
print("\t 부 서 통 계")
print(f"부서\t인원\t급여 총액\t평균 경력")
print(f"")
for d in company.departments:
    d.print_members()



# 전사 통계
print()
print("="*70)
print("\t 전 사 통 계")
print("===== 블루웨이브 사원 현황 =====")
print(f"부서\t인원\t급여 총액\t평균 경력")
company.print_report()

