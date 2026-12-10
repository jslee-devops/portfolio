# 접근 제어 · 객체 관계

> 학생 성적·사원 급여 도메인으로 클래스 설계와 has-a 관계를 연습하고, public / protected / private으로 중요한 값을 숨기기

학습 과정과 실수 기록은 [STUDY.md](STUDY.md)에 있습니다.

## 문제 정의

학생 성적과 사원 급여를 딕셔너리와 함수로 다루면 데이터와 계산 코드가 흩어지고, 급여·경력·부서처럼 연결된 정보를 한곳에서 관리하기 어렵습니다.
또 속성을 그대로 열어 두면 클래스 밖에서 잔액을 `-50000`으로 바꿔도 막을 방법이 없습니다. (실습 노트북 첫 셀의 실제 출력)

## 해결

- 딕셔너리 → 함수 → 클래스 순서로 **성적표 코드를 단계별로 클래스로 옮겼습니다.** (object_ex01~05)
- 급여 계산은 `Salary`, 경력은 `WorkHistory`로 나누고 `Employee`가 이들을 **가지도록(has-a)** 했습니다. 다시 `Department`가 사원을, `Company`가 부서를 가지게 해 부서별·전사 통계를 냈습니다. (practice~practice4)
- `Salary` 생성 시 음수, `WorkHistory`에서 잘못된 연도는 `ValueError`로 막았습니다.
- 잔액·API 키·대화 기록은 **private(`__`)으로 숨기고** getter/setter, `@property`, 마스킹(`sk-t********`), 복사본 반환(`[:]`)으로만 다루게 했습니다.

## 설계도

practice4(ERP)의 객체 관계와, 실습 노트북에서 접근 제어를 적용한 클래스입니다. (`+` public, `#` protected, `-` private)

```mermaid
classDiagram
    class Company {
        +name
        +departments : list
        +add_department(dept)
        +get_employee_count()
        +get_payroll()
        +print_report()
    }
    class Department {
        +name
        +employees : list
        +add_employees(emp)
        +get_payroll()
        +get_avg_career()
        +print_members()
    }
    class Employee {
        +name
        +dept
        +salary : Salary
        +histories : list
        +add_history(history)
        +get_career()
    }
    class Salary {
        +base_pay
        +bonus
        +overtime
        +get_total()
        +get_tax()
        +get_net()
    }
    class WorkHistory {
        +company
        +position
        +start_year
        +end_year
        +get_years()
    }
    Company "1" o-- "*" Department
    Department "1" o-- "*" Employee
    Employee "1" *-- "1" Salary
    Employee "1" o-- "*" WorkHistory

    class ApiClient {
        +service_name
        -__api_key
        #_call_count
        +get_masked_key()
        +ask(prompt)
        +get_call_count()
    }
    class ChatBot {
        +name
        -__history : list
        #_max_history
        +say(message)
        +get_history() list
        +count()
    }
```

## 정량 성과

| 항목 | 결과 |
|---|---|
| 파일 | 파이썬 파일 9개 + 실습 노트북 1개 |
| 단계별 리팩터링 | 성적표 5단계 (object_ex01~05), 급여 시스템 4단계 (practice~practice4) |
| ERP 모델 | 클래스 5개, 4개 부서·5명 집계 (급여 총액 1900.0) |
| 노트북 실습 과제 | 3개 모두 기대값과 같은 출력 (마스킹 `sk-t********`, 호출 횟수 2, 기록 3개 유지) |
| 이해도 퀴즈 | 5문제 작성, 출력 예측(Q4)은 4줄 중 3줄 정답 |
| 스스로 찾은 문제점 | 10건 → [STUDY.md](STUDY.md#2-막혔던-곳과-실수) |

## 기술 스택

Python 3.11, Jupyter Notebook

## 파일 구성

| 파일 | 내용 |
|---|---|
| `object_ex01.py` ~ `object_ex05.py` | 딕셔너리 → 함수 → 클래스로 학생 성적 모델 발전 |
| `practice.py` | `Employee` 한 클래스로 급여 계산 |
| `practice2.py` | `Salary` 분리 (has-a) |
| `practice3.py` | `WorkHistory` 추가, 경력 합계·근무 이력 |
| `practice4(ERP).py` | `Company`·`Department`까지 연결한 ERP 모델, 부서별·전사 통계 |
| `3_접근제어_실습.ipynb` | public / protected / private, 이름 맹글링, getter/setter, `@property` 실습 |
| `STUDY.md` | 학습 노트: 배운 개념, 실수와 원인, 퀴즈 기록 |

## 실행 방법

```bash
python "practice4(ERP).py"
```

부서별 통계(개발팀 2명, 인사팀·영업팀·마케팅팀 각 1명)와 전사 합계(`5명 1900.0`)가 출력됩니다.
접근 제어 실습은 `jupyter notebook`으로 `3_접근제어_실습.ipynb`를 열어 위에서부터 실행합니다.
