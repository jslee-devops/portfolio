# ============================================================
# app_chat.py - FashionRAG 채팅 버전 (카톡처럼 말풍선으로 대화해요)
# 켜는 방법:  streamlit run app_chat.py
# ============================================================
import streamlit as st
import fashion_rag_core as core

st.set_page_config(page_title="FashionRAG 채팅", layout="wide")   # 꼭 제일 먼저!
st.title("FashionRAG 채팅: 패션 스타일링 어시스턴트")


# ------------------------------------------------------------
# 냉장고(캐시): 무거운 CLIP 모델·AI 줄은 한 번만 만들어 두고 꺼내 써요
# ------------------------------------------------------------
@st.cache_resource(show_spinner="CLIP 모델과 벡터 DB를 불러오는 중...")
def load_collection():
    return core.get_collection()


@st.cache_resource(show_spinner=False)
def load_chains(vision_model):
    return core.build_chains(vision_model=vision_model)


# 비밀 열쇠가 없으면 안내만 하고 멈추기
try:
    core.check_api_key()
except ValueError as e:
    st.error(str(e))
    st.stop()


# ------------------------------------------------------------
# 옆 서랍(사이드바): 설정 + 대화 지우기
# ------------------------------------------------------------
# 대화 기록 사물함: 말풍선 하나 = {"role": "user"/"assistant", "content": 글, "result": 검색결과 또는 None}
if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("설정")
    vision_model = st.selectbox("비전 모델", ["gpt-4o-mini", "gpt-4o"],
                                help="gpt-4o 는 더 정확하지만 비용이 더 듭니다.")
    if st.button("대화 지우기"):
        st.session_state.messages = []

collection = load_collection()

# 재료 준비 + 창고 정리 (손님 한 명당 처음 한 번만)
if not st.session_state.get("data_ready"):
    with st.status("데이터 준비 상태 확인 중...", expanded=True) as status:
        bar = st.progress(0.0, text="이미지 확인 중")
        core.ensure_dataset(progress=lambda d, t: bar.progress(d / t, text=f"이미지 저장 {d}/{t}"))
        core.index_images(collection, progress=lambda d, t: bar.progress(d / t, text=f"임베딩 색인 {d}/{t}"))
        bar.progress(1.0, text="완료")
        status.update(label=f"준비 완료 - DB 이미지 {collection.count()}장", state="complete", expanded=False)
    st.session_state.data_ready = True

st.sidebar.caption(f"DB 이미지 수: {collection.count()}장")
chains = load_chains(vision_model)


# ------------------------------------------------------------
# 말풍선 그리기 도우미: 검색된 사진들 + AI 조언을 한 말풍선 안에
# ------------------------------------------------------------
def show_answer(result):
    st.caption(f"번역된 질문: {result['query_en']}")
    cols = st.columns(len(result["uris"]))
    for col, pid, uri, dist in zip(cols, result["ids"], result["uris"], result["distances"]):
        col.image(uri, caption=f"{pid} (거리 {dist:.3f})", width=250)
    st.markdown(result["answer_ko"])


# ------------------------------------------------------------
# ① 지금까지의 대화를 처음부터 다시 그리기 (다시 읽기 때마다 화면이 비워지니까!)
# ------------------------------------------------------------
with st.chat_message("assistant"):      # 인사 말풍선은 기록에 저장하지 않고 항상 맨 위에 그려요
    st.write("안녕하세요! 어떤 스타일링이 궁금하세요? 예) 하객룩으로 어울리는 원피스")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):          # role 이 "user" 면 내 말풍선, "assistant" 면 AI 말풍선
        if msg["result"]:                        # 검색 결과가 있으면 사진 + 조언
            show_answer(msg["result"])
        else:                                    # 없으면 그냥 글만
            st.write(msg["content"])


# ------------------------------------------------------------
# ② 새 질문 받기: 화면 맨 아래 입력창 (엔터 치면 query_ko 에 글이 들어와요)
#    := 는 "값을 넣으면서 동시에 검사" 하는 기호 (글이 있으면 True)
# ------------------------------------------------------------
if query_ko := st.chat_input("스타일링에 대한 질문을 입력하세요"):
    # 내 말풍선: 그리고 + 기록에 저장
    with st.chat_message("user"):
        st.write(query_ko)
    st.session_state.messages.append({"role": "user", "content": query_ko, "result": None})

    # AI 말풍선: 주방에 요리 부탁하고 결과 그리기 + 기록에 저장
    with st.chat_message("assistant"):
        try:
            with st.spinner("번역 -> 이미지 검색 -> 스타일링 조언 생성 중..."):
                result = core.ask(collection, chains, query_ko.strip())
            show_answer(result)
            st.session_state.messages.append(
                {"role": "assistant", "content": result["answer_ko"], "result": result})
        except Exception as e:
            # 오류도 말풍선으로 안내하고 기록에는 남기지 않아요 (다음 질문 때 또 보이지 않게)
            st.error(f"처리 중 오류가 발생했습니다: {e}")
