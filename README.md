<div align="center">

# AI 서비스 개발 학습 포트폴리오

LLM·RAG부터 Python 객체지향, 네트워크, FastAPI 백엔드까지<br>
**현대 AI Insight Campus · AI 서비스 개발 과정**에서 직접 작성한 코드와 학습 기록

![Last commit](https://img.shields.io/github/last-commit/8113jsl-ui/portfolio?style=flat-square)
![Commit activity](https://img.shields.io/github/commit-activity/m/8113jsl-ui/portfolio?style=flat-square&label=commits%2Fmonth)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white)

</div>

## 📌 소개

수업에서 만든 실습·과제를 주제별 `week_*` 폴더로 정리한 저장소입니다.
완성된 코드만 올리지 않고, **각 폴더에 무엇을 왜 만들었는지(README)와 어떻게 공부했는지(STUDY.md)를 함께** 남깁니다.

- 폴더마다 **문제 정의 → 해결 → 설계도 → 정량 성과** 순서의 README
- 막혔던 곳과 실수, 예측 퀴즈 결과를 적은 **STUDY.md** (작성 중)
- 파일 하나에 커밋 하나, [Conventional Commits](https://www.conventionalcommits.org/ko/v1.0.0/) 규칙

## 🗺️ 학습 로드맵

실제로 공부한 순서(원본 파일 날짜 기준)입니다.

<p align="center">
  <img src="docs/diagrams/roadmap.svg" alt="학습 로드맵: LLM·RAG → AI 서비스 → Python OOP → 네트워크 → 백엔드·DB" width="900">
</p>

> 구조도는 [D2](https://d2lang.com)로 그렸습니다. 원본: [`docs/diagrams/roadmap.d2`](docs/diagrams/roadmap.d2)

## 📂 프로젝트

### ① LLM · RAG

| 폴더 | 내용 | 기술 |
|---|---|---|
| [week_llm_chatbot](./week_llm_chatbot) | LangChain LCEL로 LLM 처리 흐름을 체인으로 구성, CLI 페르소나 챗봇 | LangChain(LCEL), OpenAI API |
| [week_rag_chatbot](./week_rag_chatbot) | 의미 검색 + BM25를 RRF로 합치고 리랭커로 재정렬, 소득세법 멀티 RAG 챗봇 | LangChain, 벡터 DB, BM25, Reranker |
| [week_rag_parser](./week_rag_parser) | PDF 유형(텍스트/스캔) 판별 후 Unstructured API로 파싱 | PyMuPDF, Unstructured |
| [week_multimodal_rag](./week_multimodal_rag) | PDF의 텍스트·표·이미지를 분리·요약하고 다중 벡터 검색으로 답변 | LangChain, Unstructured, GPT-4o Vision, MultiVectorRetriever |

### ② AI 서비스

| 폴더 | 내용 | 기술 |
|---|---|---|
| [week_fashion_rag](./week_fashion_rag) | 이미지와 텍스트를 함께 검색해 패션 아이템을 추천하는 멀티모달 RAG | CLIP, 벡터 DB, OpenAI API |
| [week_streamlit](./week_streamlit) | FashionRAG를 검색형·채팅형 웹 화면으로 서비스 | Streamlit, CLIP, OpenAI API |

### ③ Python 객체지향

| 폴더 | 내용 | 상태 |
|---|---|---|
| [week_class_object](./week_class_object) | 클래스·객체, 생성자·소멸자, 자원 정리 (`with`) | ✅ |
| [week_access_control](./week_access_control) | public/protected/private, getter·setter, has-a 관계(ERP 모델) | ✅ |
| week_inheritance | 상속과 오버라이딩, RPG 과제 | 🕒 업로드 예정 |
| week_polymorphism | 공통 인터페이스로 if-elif 없이 여러 객체 처리 | 🕒 업로드 예정 |
| week_solid_design_pattern | SOLID 원칙과 디자인 패턴 | 🕒 업로드 예정 |

### ④ 네트워크

| 폴더 | 내용 | 상태 |
|---|---|---|
| week_tcp_socket | 소켓 기초 → 줄 단위 프로토콜 → 멀티 클라이언트 → 채팅 서버 (`socket`, `threading`) | 🕒 업로드 예정 |

### ⑤ 백엔드 · DB

| 폴더 | 내용 | 상태 |
|---|---|---|
| week_fastapi_memo | 첫 FastAPI 서버, SQLAlchemy로 MySQL 메모 테이블 연결 | 🕒 업로드 예정 |
| week_fastapi_basic | 라우팅, 경로·쿼리 매개변수, Pydantic 요청 검증 | 🕒 업로드 예정 |
| week_fastapi_mysql | PyMySQL로 회원 관리(v1 한 파일 → v2 계층 분리)와 상품 재고 과제 | 🕒 업로드 예정 |
| week_sqlalchemy_orm | SQLAlchemy 모델, `Depends` 세션 주입, 입력·조회 패턴 | 🕒 업로드 예정 |
| [fastapi_basic](./fastapi_basic) | 스레드·Queue 생산자-소비자, FastAPI threadpool, 회원 관리 MySQL | ✅ |

> 🕒 표시는 매일 순서대로 커밋하고 있는 폴더입니다. 올라가면 링크가 생깁니다.

## 🛠️ 기술 스택

| 분야 | 기술 |
|---|---|
| 언어 | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) |
| LLM · RAG | ![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white) ![OpenAI](https://img.shields.io/badge/OpenAI_API-412991?style=flat-square&logo=openai&logoColor=white) ![CLIP](https://img.shields.io/badge/CLIP-555555?style=flat-square) ![Unstructured](https://img.shields.io/badge/Unstructured-555555?style=flat-square) |
| 백엔드 · DB | ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white) ![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white) ![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=flat-square&logo=sqlalchemy&logoColor=white) ![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=flat-square&logo=pydantic&logoColor=white) |
| 프론트엔드 · 도구 | ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white) ![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white) ![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white) |

## 🗂️ 폴더 구조

```text
portfolio/
├── README.md                ← 지금 보고 있는 파일
├── docs/diagrams/           ← 구조도 원본(.d2)과 이미지(.svg)
├── week_<주제>/
│   ├── README.md            ← 문제 정의 · 해결 · 설계도 · 정량 성과
│   ├── STUDY.md             ← 배운 개념 · 실수와 원인 · 퀴즈 기록
│   └── *.py / *.ipynb       ← 실습 코드
└── fastapi_basic/           ← FastAPI 심화 실습 (스레드 · MySQL)
```

## 📝 기록 규칙

| 항목 | 규칙 |
|---|---|
| 커밋 | 파일 1개 = 커밋 1개, `feat(oop): ...`, `docs(rag): ...` 같은 Conventional Commits |
| 보안 | API 키·비밀번호는 `.env`에만 저장(저장소에 올리지 않음), 코드에는 `YOUR_API_KEY` 같은 자리 표시자 |
| 개인정보 | 실습 데이터의 실명·연락처·내부 IP는 가명·`XX`로 대체 |
| 근거 | STUDY.md는 실제 코드·주석·실행 출력에 남은 내용만 기록 |

## ▶️ 실행 방법

각 폴더의 README에 실행 방법이 있습니다. 공통 준비:

```bash
python -m venv .venv
.venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt # 폴더에 있는 경우
```

OpenAI·Unstructured API 키나 DB 접속 정보가 필요한 폴더는 `.env` 파일을 만들어 값을 넣은 뒤 실행합니다.
