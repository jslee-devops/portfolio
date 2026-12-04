# 회원 관리 API v2 (FastAPI + MySQL)

FastAPI와 MySQL로 만든 회원 관리 서비스입니다. 한 파일(`main.py`)에 모아 둔 [v1](../v1) 코드를 역할별 계층으로 나누고, JSON API와 HTML 화면이 같은 업무 로직을 쓰도록 구성했습니다.

> 이 코드를 만들며 정리한 노트는 [스터디 노트](../study/README.md)에 있습니다. (구조 비교 · 핵심 개념 · 트러블슈팅)

## 주요 기능

- 회원가입 (전화번호 중복 방지, 비밀번호 bcrypt 해시 저장)
- 회원 목록·상세 조회 (응답에 비밀번호 미포함)
- 비밀번호 변경 (현재 비밀번호 확인, 동일 비밀번호 거부)
- 회원 탈퇴 (비밀번호 확인)
- HTML 화면 (가입 폼, 목록, 상세, 비밀번호 변경, 탈퇴)

## 기술 스택

| 구분 | 사용 기술 |
|---|---|
| 웹 프레임워크 | FastAPI (APIRouter, Depends, lifespan) |
| DB | MySQL, PyMySQL (DictCursor) |
| 검증 | Pydantic v2 |
| 보안 | bcrypt |
| 화면 | Jinja2 Templates |

## 계층 구조

```
v2/
├── main.py              앱 생성, lifespan(init_db), 라우터 등록
├── requirements.txt
├── templates/           Jinja2 템플릿 (base, index, signup, detail)
├── docs/                API 테스트 결과서와 스크린샷
└── app/
    ├── config.py        DB 접속 정보 (환경변수)
    ├── database.py      DB 연결, get_db 의존성, 테이블 생성
    ├── schemas.py       Pydantic 모델 (요청 검증 / 응답 형식)
    ├── security.py      bcrypt 해시·검증
    ├── crud.py          SQL 실행 (conn을 매개변수로 받음)
    ├── services.py      업무 규칙 (중복, 본인 확인) → HTTPException
    └── routers/
        ├── api_users.py JSON API
        └── pages.py     HTML 화면
```

| 상태 코드 | 발생 계층 |
|---|---|
| 422 (입력 검증) | `schemas.py` (Pydantic) |
| 409, 404, 401, 400 (업무 규칙) | `services.py` |
| SQL 실행 | `crud.py` (규칙 판단 없이 SQL만) |

DB 연결은 `get_db`가 요청마다 열고 응답 후 닫으며, 계층 함수는 첫 번째 인자로 `conn`을 받습니다.

## API

| 메서드 | 경로 | 설명 | 성공 |
|---|---|---|---|
| POST | `/api/users` | 회원가입 | 201 |
| GET | `/api/users` | 회원 목록 | 200 |
| GET | `/api/users/{user_id}` | 회원 상세 | 200 |
| PUT | `/api/users/{user_id}/password` | 비밀번호 변경 | 200 |
| DELETE | `/api/users/{user_id}` | 회원 탈퇴 | 200 |

## 테스트

Postman으로 22개 케이스를 수행했고 모두 기대한 응답 코드와 일치했습니다.
케이스별 요청·응답 스크린샷은 **[API 테스트 결과서](docs/api-test.md)**에 있습니다.

| 엔드포인트 | 케이스 수 | 확인한 응답 코드 |
|---|---|---|
| 회원가입 | 9 | 201, 409, 422 |
| 목록 조회 | 1 | 200 |
| 상세 조회 | 3 | 200, 404, 422 |
| 비밀번호 변경 | 5 | 200, 401, 404, 422 |
| 회원 탈퇴 | 4 | 200, 401, 404, 422 |

## 실행 방법

1. 의존성을 설치합니다.
   ```bash
   pip install -r requirements.txt
   ```
2. MySQL 접속 비밀번호를 환경변수로 지정합니다. 코드의 기본값 `your_db_password`는 자리 표시자입니다.
   ```powershell
   $env:DB_PASSWORD="본인_MySQL_비밀번호"
   ```
3. v2 폴더에서 서버를 실행합니다.
   ```bash
   uvicorn main:app --reload
   ```

서버가 시작되면 `init_db()`가 DB(`fastapi_db`)와 `user2` 테이블을 만듭니다. API 문서는 `http://127.0.0.1:8000/docs`에서 볼 수 있습니다.
