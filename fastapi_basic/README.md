# fastapi_basic

FastAPI 학습 기록 저장소입니다.

## 구성

| 폴더 | 내용 |
|---|---|
| [step_user_mysql/v1](step_user_mysql/v1) | 회원 관리 v1 — `main.py` 한 파일에 DB·검증·API·화면을 모두 구현 |
| [step_user_mysql/v2](step_user_mysql/v2) | 회원 관리 v2 — 역할별 계층(config / database / schemas / security / crud / services / routers)으로 분리. [API 테스트 결과서](step_user_mysql/v2/docs/api-test.md) 포함 |
| [step_user_mysql/study](step_user_mysql/study) | 스터디 노트 — v1→v2 구조 비교, 핵심 개념, 트러블슈팅 |

## 참고

- DB 비밀번호 등 민감한 값은 `your_db_password`처럼 자리 표시자로 바꿔 두었습니다. 실행할 때는 본인 값으로 바꾸거나 환경변수로 지정하세요.
