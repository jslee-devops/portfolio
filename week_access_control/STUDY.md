# 스터디 노트: 접근 제어 · 객체 관계(has-a)

딕셔너리로 다루던 학생 성적 데이터를 클래스로 옮기고, 사원·급여·경력·부서·회사를 객체끼리 연결(has-a)하는 연습을 했습니다.
이어서 public / protected / private 세 가지 표기와 이름 맹글링, getter·setter·`@property`로 값을 숨기고 정해진 통로로만 바꾸게 하는 방법을 배웠습니다.
파이썬 파일 9개와 노트북 1개의 코드, 내가 적은 주석·퀴즈 답, 실행 출력을 근거로 정리했습니다.

| 순서 | 파일 | 한 일 |
|---|---|---|
| 1 | [object_ex01.py](object_ex01.py) | 학생 5명 성적을 딕셔너리 리스트로 저장하고 총점·평균 출력 |
| 2 | [object_ex02.py](object_ex02.py) | 딕셔너리를 돌려주는 `create_student()` 함수로 학생 생성 |
| 3 | [object_ex03.py](object_ex03.py) | 총점·평균·문자열 변환을 함수 3개로 분리 |
| 4 | [object_ex04.py](object_ex04.py) | 같은 데이터를 `Student` 클래스와 생성자로 옮김 |
| 5 | [object_ex05.py](object_ex05.py) | 함수 3개를 `Student`의 메서드로 옮겨 성적표 출력 |
| 6 | [practice.py](practice.py) | `Employee` 한 클래스에서 총액·세금(10%)·실수령액 계산 |
| 7 | [practice2.py](practice2.py) | 급여 계산을 `Salary` 클래스로 분리하고 `Employee`가 가지게 함 (has-a) |
| 8 | [practice3.py](practice3.py) | `WorkHistory` 리스트를 추가해 경력 합계와 근무 이력 출력 |
| 9 | [practice4(ERP).py](practice4(ERP).py) | `Company` → `Department` → `Employee` 구조로 부서별·전사 통계, 음수 급여·잘못된 연도 검사 |
| 10 | [3_접근제어_실습.ipynb](3_접근제어_실습.ipynb) | public·protected·private, 이름 맹글링, getter/setter, `@property`, 실습 3개 (Student, ApiClient, ChatBot v3), 퀴즈 5문제 |

## 1. 배운 개념

### 딕셔너리 → 함수 → 클래스 (object_ex01~05)
- 같은 성적표를 딕셔너리 → `create_student()` 함수 → `Student` 클래스 순서로 다시 만들었습니다.
- `student_get_sum(student)`처럼 데이터를 인자로 받던 함수가, 클래스 안으로 들어가면서 `self.student_get_sum()`이 되었습니다.
  - 내 주석: "create_student = `__init__` 생성자 역할"

### 객체가 객체를 가지기 (has-a, practice2~4)
- `Employee`가 `Salary` 객체를 속성으로 가지고, 급여 계산은 `self.salary.get_total()`처럼 **`Salary`에 맡겼습니다.**
  - 내 주석: "Salary 클래스 : 급여 계산만 담당"
- 경력은 생성자에서 받지 않고 `add_history()`로 `WorkHistory` 객체를 하나씩 쌓았습니다. 경력이 없는 사원은 "이력 없음(신입)"으로 출력됩니다.
- ERP 버전에서는 `Company`가 `Department` 리스트를, `Department`가 `Employee` 리스트를 가지고, 인원·급여 총액·평균 경력을 아래에서 위로 모아 계산했습니다.
- 생성 시점 검사: `Salary`에 음수가 들어오면 `ValueError`, `WorkHistory`에서 퇴사 연도가 입사 연도보다 앞서면 `ValueError`를 냅니다.

### public / protected / private

| 표기 | 직접 확인한 결과 |
|---|---|
| `name` (public) | 밖에서 읽기·수정 모두 됨. 보호 장치가 없으면 잔액을 `-50000`으로 바꿔도 그대로 들어감 |
| `_salary` (protected) | 밖에서 `e1._salary`를 읽어도 에러가 안 남. "약속"일 뿐이고, 자식 클래스(`Manager`)에서 쓰라고 두는 표기 |
| `__balance` (private) | 밖에서 `acc.__balance`를 읽으면 `AttributeError: 'BankAccount' object has no attribute '__balance'` |

### 이름 맹글링
- `acc.__dict__`를 찍으면 `{'owner': '하늘', '_BankAccount__balance': 10000}`으로, `__balance`가 `_클래스이름__balance`로 바뀌어 저장됩니다.
- 밖에서 `c.__count = 100`을 넣으면 **새 public 속성이 하나 더 생길 뿐** 진짜 값은 그대로입니다. `{'_Counter__count': 0, '__count': 100}`
  - 내 설명: "c.__count = 100가 아닌 → _Counter__count = 100으로 해야 Counter 클래스의 __count 데이터가 변경된다"

### getter / setter / `@property`
- private으로 숨긴 뒤 `get_balance()`(읽기), `deposit()`·`withdraw()`(쓰기)로만 바꾸게 하고, **쓰는 메서드 안에서 검사**를 넣었습니다. (0 이하 입금, 잔액보다 큰 출금 거절)
- `@property`를 붙이면 `acc.balance`처럼 괄호 없이 읽을 수 있고, setter를 만들지 않으면 `acc.balance = ...`가 `property 'balance' of 'BankAccount' object has no setter`로 막힙니다.

### 실습에서 쓴 보호 방법
- `ApiClient`: 키는 `__api_key`로 숨기고 밖에는 `get_masked_key()`로 앞 4글자만 보여 줍니다. (`sk-test-1234` → `sk-t********`)
- `ChatBot v3`: 기록 `__history`를 돌려줄 때 `[:]`로 **복사본**을 줘서, 밖에서 `clear()`해도 원본 3개가 그대로 남는 것을 확인했습니다.

## 2. 막혔던 곳과 실수

실행 출력과 코드에서 찾은 실수들입니다. 실습 3개는 기대값과 똑같이 나왔지만, 그 밖의 코드에 남은 문제가 있었습니다.

| 파일 | 증상 (출력) | 원인 | 고치는 법 |
|---|---|---|---|
| 3_접근제어 (Employee) | 주석에는 "4000을 그대로 볼 수 있음"인데 출력은 `1000` | 다른 셀의 값(4000)을 주석에 그대로 적음 | 주석을 실제 값과 맞추기 |
| 3_접근제어 실습 1 | `is_pass()`가 60점 미만일 때 `False`가 아니라 `None`을 돌려줌 (테스트 코드에서 호출하지 않아 드러나지 않음) | `if`만 있고 `else`/기본 `return`이 없음. 생성자도 점수 범위를 검사하지 않음 | `return self.__score >= 60`, 생성자에서도 `set_score()`로 검사 |
| 3_접근제어 (Manager) | `보너스 400.0만원` (기대 형식: `N만원`) | `self._salary * 0.1`로 계산해 실수가 됨 | `self._salary // 10` 또는 `int(...)` |
| object_ex01.py | `Students` 클래스를 만들었지만 `__del__`의 "삭제되었습니다" 메시지가 한 번도 안 나옴 | 클래스를 정의만 하고 실제 출력은 딕셔너리 리스트로 함 | `Students(...)` 객체 리스트로 바꿔 사용 |
| object_ex02·03.py | 5명 모두 `320 / 80.0`으로 똑같이 출력 | 학생 5명의 점수를 같은 값(90, 80, 100, 50)으로 복사함 | 학생마다 다른 점수를 넣어야 계산이 맞는지 확인 가능 |
| object_ex04.py | 실행해도 아무것도 출력되지 않음 | `students[0].name`처럼 값만 적고 `print`하지 않음 (노트북과 달리 .py는 값을 자동 출력하지 않음) | `print(students[0].name)` |
| practice3·4.py | `WorkHistory.to_string`에 "메소드 오버라이딩" 주석 | 부모 클래스가 없어서 덮어쓸 메서드가 없음 | 주석을 "문자열 변환 메서드"로 정정 |
| practice4(ERP).py | 마지막 줄 `블루웨이브 전체	5명	1900.0` 에 평균 경력 칸이 없음 (헤더는 4칸) | `print_report()`가 3개 값만 출력하고, 회사 이름도 `self.name` 대신 문자열로 직접 씀 | `self.name` 사용, 전사 평균 경력 계산 추가 |
| practice4(ERP).py | 같은 해 입·퇴사(0년)도 `ValueError` | 조건이 `end_year <= start_year`인데 메시지는 "입사년도가 퇴사년도보다 클 수 없습니다" | 조건을 `<`로 바꾸거나 메시지를 조건에 맞춤 |
| practice4(ERP).py | `Employee("이름")`처럼 급여 없이 만들면 `to_string()`에서 에러가 날 구조 | `salary=0` 기본값이 `Salary` 객체가 아니라 숫자 | 기본값을 `None`으로 두고 검사하거나 `Salary(0, 0, 0)` 사용 |

> 실습의 테스트 코드는 기대값을 확인하지만, 테스트가 부르지 않는 메서드(`is_pass`)나 `.py` 파일의 출력 형식은 직접 확인해야 한다는 것을 알게 됐습니다.

## 3. 퀴즈·예측 기록

| 문제 | 내 답 / 예측 | 실제 | 결과 |
|---|---|---|---|
| Q1. `name`, `_name`, `__name` 차이 | public(밖에서 읽기·수정 가능) / protected(자식까지, 차단되지는 않음) / private(클래스 안에서만) | - | 맞음 |
| Q2. `__balance`는 어떤 이름으로? | `_BankAccount__balance` | `__dict__`에서 확인 | 맞음 |
| Q3. 편의점 비유의 창고 | `_name` (protected) | - | 맞음 |
| Q4. `Box` 출력 예측 | `1 2 3` → `1 2` → `c 는 직접 못 봄` → **AttributeError** | `1 2 3` → `1 2` → `c 는 직접 못 봄` → **3** | 4줄 중 3줄 맞음 |
| Q5. API 키는 어디에? | private. public/protected는 쉽게 조회·변경되어 보안 취약점 | - | 맞음 |

- Q4: 마지막 줄은 `box._Box__c`로 **바뀐 이름을 직접 쓴 것**이라 에러 없이 `3`이 나옵니다. private은 "완전 차단"이 아니라 "이름을 바꿔 실수를 막는 것"입니다.

## 4. 다음에 할 것
- 위 표의 실수 10건 고치기 (특히 `is_pass()`의 `None` 반환, ERP 전사 통계 줄)
- `Salary`의 급여 값과 `Employee`의 경력 리스트처럼 **밖에서 바꾸면 안 되는 값**을 private + getter로 바꿔 보기
- 상속(`week_inheritance`)에서 protected(`_`)와 private(`__`)이 자식 클래스에서 어떻게 다르게 동작하는지 이어서 확인
