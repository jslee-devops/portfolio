# 클래스·객체 · 생성자·소멸자

> 파이썬 객체지향 기초: 데이터와 기능을 클래스로 묶고, 객체가 생길 때 준비하고 사라질 때 정리하기

학습 과정과 실수 기록은 [STUDY.md](STUDY.md)에 있습니다.

## 문제 정의

함수와 딕셔너리만으로 학생·계좌·챗봇 데이터를 다루면 데이터와 그 데이터를 바꾸는 코드가 흩어지고, 객체를 만든 뒤 속성을 하나씩 따로 넣어야 해서 빠뜨리기 쉽습니다.
또 DB 연결이나 파일처럼 **열었으면 반드시 닫아야 하는 자원**을 코드 곳곳에서 직접 관리해야 합니다.

## 해결

- 데이터(속성)와 기능(메서드)을 **클래스 하나로 묶었습니다.** (Student, BankAccount, ChatBot, Product, PointCard, TodoList)
- `__init__`에서 객체를 **한 번에 초기화하고 값을 검사**했습니다. (음수 나이·길이를 0으로 보정, 빈 사용자 이름은 `ValueError`)
- `__del__`과 `with` 문(`__enter__`/`__exit__`)으로 **자원 정리를 자동화**했습니다. (DBConnection, Session, FileLogger)
- 봇 수·접속자 수처럼 공유해야 하는 값은 **클래스 변수**, 대화 기록처럼 객체마다 달라야 하는 값은 **인스턴스 변수**로 나눴습니다.
- 은행 시스템에서는 `Bank`가 `Account`를 가지고(has-a) 이체를 `Account`에 **위임**하도록 역할을 나눴습니다.

## 설계도

복습테스트 심화 2 (은행 시스템)와 복습학습지 심화 (세션·로거)의 구조입니다.

```mermaid
classDiagram
    class Bank {
        name
        accounts : dict~owner, Account~
        open_account(owner, balance)
        find(owner)
        transfer(from_owner, to_owner, amount)
        total_balance()
        richest()
    }
    class Account {
        owner
        balance
        log : list
        deposit(amount) bool
        withdraw(amount) bool
        transfer(target, amount) bool
    }
    Bank "1" o-- "*" Account : 관리
    Bank ..> Account : transfer 위임

    class Session {
        active$ : int
        total_created$ : int
        ok
        sid
        __init__(user)
        __del__()
    }
    class FileLogger {
        path
        lines
        closed
        log(msg, level) bool
        close()
        __enter__()
        __exit__()
        __del__()
    }
```

## 정량 성과

| 항목 | 결과 |
|---|---|
| 실습 노트북 | 4개 |
| 실습 과제 | 6개 (클래스·객체 3, 생성자·소멸자 3) |
| 자동 채점 문제 | **10문제 + 보너스 1개 모두 통과** |
| 예측 퀴즈 | 3문제 중 2문제 정답, 1문제는 5개 상황 중 3개 정답 |
| 스스로 찾은 출력 오류 | 6건 (채점은 통과했지만 예상 출력과 다른 곳 포함) → [STUDY.md](STUDY.md#2-막혔던-곳과-실수) |

## 기술 스택

Python 3.11, Jupyter Notebook

## 파일 구성

| 파일 | 내용 |
|---|---|
| `1_class_object_실습.ipynb` | 클래스·객체 실습 |
| `2_생성자소멸자_실습.ipynb` | 생성자·소멸자 실습 |
| `생성자소멸자_복습학습지.ipynb` | 생성자·소멸자 복습 (자동 채점 5문제 + 보너스) |
| `class_object_복습테스트.ipynb` | 클래스·객체 복습 테스트 (자동 채점 5문제) |
| `STUDY.md` | 학습 노트: 배운 개념, 실수와 원인, 예측 퀴즈 기록 |

## 실행 방법

```bash
pip install jupyter
jupyter notebook
```

노트북을 위에서부터 순서대로 실행합니다. 각 문제 아래의 🧪 셀을 실행하면 `🎉 통과!`가 출력됩니다.
