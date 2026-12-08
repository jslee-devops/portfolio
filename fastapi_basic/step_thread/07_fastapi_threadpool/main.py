# =====================================================================
#  [쓰레드 07] FastAPI와 쓰레드 — def vs async def  (학생용)
# =====================================================================
#  ▶ 실행 순서
#    터미널 1 :  uvicorn main:app          (이 폴더에서)
#    터미널 2 :  python client.py          (완성본 제공 — 동시 요청 5개씩)
#
#  📚 작업 순서 : TODO 1 → 3
#  ✅ 완성 기준 (요청 5개 동시)
#    /sync          약 1~1.6초 · 서로 다른 워커 쓰레드 5개
#    /async-block   약 5~5.5초 · MainThread 1개
#    /async-ok      약 1~1.5초 · MainThread 1개
# =====================================================================
import asyncio
import threading
import time

from fastapi import FastAPI

app = FastAPI(title="쓰레드 실습 07")


def thread_name() -> str:
    """(완성본 제공) 워커 쓰레드는 이름이 같아서 ID 끝자리를 붙여 구분"""
    t = threading.current_thread()
    return f"{t.name} #{t.ident % 10000}"


# TODO 1: GET /sync — def 함수
#   time.sleep(1) 후 {"type": "def + time.sleep", "thread": thread_name()} 반환
@app.get("/sync")
def get_sync():
    time.sleep(1.0)
    return {"type": "def + time.sleep", "thread": thread_name()}


# TODO 2: GET /async-block — async def 함수
#   time.sleep(1) 후 {"type": "async def + time.sleep", "thread": thread_name()} 반환
#   ※ 일부러 잘못된 코드를 만들어 보는 것! (await 없는 동기 대기)
@app.get("/async-block")
async def get_async_block():
    time.sleep(1.0)
    return {"type": "async def + time.sleep", "thread": thread_name()}


# TODO 3: GET /async-ok — async def 함수
#   await asyncio.sleep(1) 후 {"type": "async def + await asyncio.sleep", "thread": thread_name()} 반환
@app.get("/async-ok")
async def get_async_ok():
    await asyncio.sleep(1)
    return {"type": "async def + await asyncio.sleep", "thread": thread_name()}

# ---------------------------------------------------------------------
# 🤔 생각해 보기
#   1) /async-block 이 5초 걸리는 동안 브라우저로 /async-ok 에 접속하면?
"""time.sleep이 이벤트 루프(MainThread)를 막고 있어서 /async-ok는 즉시 응답하지 못합니다. 
/async-block이 끝날 때까지 대기하다가 응답합니다. 그래서 async def 안에서는 블로킹 호출을 쓰면 안 됩니다."""

#   2) 실습 02(get_db)의 create_user를 async def로 바꾸면 어떤 문제가 생길까?
"""이 폴더의 02에는 get_db가 없어서 step_user_mysql 같은 DB 예제를 가리키는 것으로 보고 답합니다. 
동기 DB 드라이버 호출이 이벤트 루프를 막아 DB 응답을 기다리는 동안 다른 모든 요청이 멈춥니다. def로 두면 쓰레드풀에서 실행돼 서로 영향을 주지 않습니다."""

#   3) /sync 의 쓰레드 이름이 모두 'AnyIO worker thread'인 이유는? (05의 thread_name_prefix 참고)
"""FastAPI(Starlette)가 def 엔드포인트를 AnyIO의 쓰레드풀에서 실행하는데, 
AnyIO가 워커 쓰레드를 만들 때 이름을 고정해 붙이기 때문입니다. 
05에서는 thread_name_prefix로 직접 이름을 지정했지만, 
여기서는 라이브러리가 정한 이름이라 그대로 나옵니다. 
그래서 thread_name()에서 ident 끝자리를 붙여 구분합니다."""
# ---------------------------------------------------------------------
