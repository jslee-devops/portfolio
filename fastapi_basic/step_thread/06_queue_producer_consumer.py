# =====================================================================
#  [쓰레드 06] Queue — 생산자 · 소비자 패턴  (학생용)
# =====================================================================
#  📌 주문 접수(생산자 1명)가 큐에 넣고, 요리사(소비자 3명)가 꺼내서 처리
#
#  📚 작업 순서 : TODO 1 → 4
#  ▶ 실행 : python 06_queue_producer_consumer.py
#  ✅ 완성 기준 : 주문 9개 처리 · 약 0.9초 · 요리사 3명이 3개씩 나눠 처리
# =====================================================================
import queue
import threading
import time

orders: queue.Queue = queue.Queue()     # 내부에 Lock이 있어 여러 쓰레드가 안전하게 사용
done_log = []
log_lock = threading.Lock()

# 큐 maxsize
# orders: queue.Queue = queue.Queue(maxsize=3)
    # 생산자가 너무 주문을 빨리 받으면 힘들기 때문에,
    # 최대 주문 개수를 제한해서 주문서 put()을 제한할 수 있다



def cook() -> None:
    """소비자"""
    name = threading.current_thread().name
    while True:
        # TODO 1:
        #   ① order = orders.get()          ← 비어 있으면 들어올 때까지 기다림
        #   ② order가 None이면 (종료 신호) orders.task_done() 후 break
        #   ③ time.sleep(0.3)               ← 요리 시간
        #   ④ with log_lock: done_log.append((order, name))
        #   ⑤ print(f"  🍳 {name}: {order} 완료")
        #   ⑥ orders.task_done()            ← "하나 처리 끝" 알림 (빠뜨리면 join이 영원히 대기!)
        order = orders.get()   # 큐(orders)에서 주문 가져옴
        if order is None:      # 큐에 주문이 없다면,
            orders.task_done() # task_done을 하고
            break              # 끝낸다
        time.sleep(0.3)
        with log_lock:
            done_log.append((order, name))
            print(f"  🍳 {name}: {order} 완료")
            orders.task_done()    # 요리 1개 처리 완료 → 큐의 미완료 카운터 -1 (0이 되면 join()이 풀림)


def take_orders() -> None:
    for i in range(1, 10):          # 1~9, "주문 5" 같은 오타 방지
        order = f"주문{i}"
        orders.put(order)
        print(f"  📝 접수: {order}")


start = time.perf_counter() # 요리사가 일하는 시간 측정 (관리자가 관리하기 위해)


# TODO 3: 요리사 쓰레드 3개 생성 (name="요리사1"~"요리사3") 후 start
chefs = []
for i in range(1, 4):
    t = threading.Thread(target=cook, name=f"요리사{i}")   # cook 뒤에 () 없음!
    t.start()
    chefs.append(t)

# # 강사님 방식
# chefs = [threading.Thread(target=cook, name=f"요리사{i}") for i in range(1, 4)]
# for chef in chefs: 
#     chef.start()



# TODO 4:
#   ① orders.join()                       ← 넣은 주문이 모두 task_done 될 때까지 대기
#   ② 요리사 수만큼 orders.put(None)       ← 종료 신호
#   ③ 모든 요리사 join()
take_orders()
orders.join()   # ← 넣은 주문이 모두 task_done 될 때까지 대기

for _ in chefs: orders.put(None)

for c in chefs: c.join()


print(f"\n  처리한 주문 {len(done_log)}개  ⏱ {time.perf_counter() - start:.2f}초")


# ---------------------------------------------------------------------
# 🤔 생각해 보기
#   1) ⑥ task_done()을 빠뜨리면 어떻게 될까?
"""큐의 미완료 카운터가 줄지 않아 queue.join()이 영원히 반환되지 않고 프로그램이 멈춥니다. 
    요리사 쓰레드는 계속 get()으로 꺼내 일하지만, "다 끝났다"는 신호가 안 갑니다."""

#   2) 종료 신호(None)를 요리사 수보다 적게 넣으면?
"""None(종료 신호)을 받지 못한 요리사는 get()에서 영원히 대기해 종료되지 않습니다. 
    따라서 join()으로 쓰레드를 기다리는 경우 프로그램이 멈춥니다. 요리사 수만큼 None을 넣어야 합니다."""

#   3) FastAPI의 쓰레드 풀도 내부적으로 "일을 넣고 → 일꾼이 꺼내 가는" 구조다.
#      ThreadPoolExecutor와 이 예제의 공통점은?
"""둘 다 내부에 작업 큐가 있고, 고정된 수의 일꾼 쓰레드가 큐에서 작업을 꺼내 처리합니다. 
    submit()은 큐에 put하는 일이고, 워커는 소비자 역할을 합니다. 쓰레드를 요청마다 새로 만들지 않고 재사용하는 점도 같습니다."""
# ---------------------------------------------------------------------




# =====================================================================
#  시나리오 1. maxsize를 작게 → 요리사 삶의 질 UP (백프레셔)
# =====================================================================
#  주문서 꽂이(큐)에 자리가 2칸뿐이면, 주문이 폭주해도 접수 담당이 꽉 찬 꽂이 앞에서 기다린다.
#  (maxsize가 없으면 주문이 무한정 쌓여 요리사는 끝없는 주문서 더미를 마주하게 됨)
def scenario1_bounded_queue() -> None:
    print("\n▶ 시나리오 1: maxsize=2 (꽂이가 가득 차면 접수 담당이 대기)")
    q: queue.Queue = queue.Queue(maxsize=2)

    def producer() -> None:
        for i in range(1, 7):
            t0 = time.perf_counter()
            q.put(f"주문{i}")                        # 꽂이가 꽉 차면 여기서 블로킹
            print(f"  📝 접수: 주문{i} (꽂이 대기 {time.perf_counter() - t0:.1f}초)")
        for _ in range(2):
            q.put(None)                              # 요리사 2명 → 종료 신호 2개

    def cook() -> None:
        name = threading.current_thread().name
        while True:
            order = q.get()
            if order is None:
                break
            time.sleep(0.3)
            print(f"  🍳 {name}: {order} 완료")

    chefs = [threading.Thread(target=cook, name=f"요리사{i}") for i in range(1, 3)]
    for c in chefs:
        c.start()
    producer()
    for c in chefs:
        c.join()


# =====================================================================
#  시나리오 2. 기본 코드 그대로, 요리사 수(세부 설정)만 바꿔 본다
# =====================================================================
#  기본 코드(큐 → 요리사 N명 → task_done/join/종료 신호)에서 바꾸는 값은 요리사 수와 주문 수뿐.
#  주문 9개 · 요리 0.3초 기준: 소요 시간 ≈ ceil(주문 수 / 요리사 수) × 0.3초
#   → 요리사를 늘려도 "라운드 수"가 안 줄면 시간은 그대로다 (3명과 4명이 같은 이유).
def run_kitchen(chef_count: int, order_count: int, cook_time: float = 0.3):
    q: queue.Queue = queue.Queue()
    served: dict[str, int] = {}                      # 요리사별 처리 개수
    lock = threading.Lock()

    def cook() -> None:
        name = threading.current_thread().name
        while True:
            order = q.get()
            if order is None:
                q.task_done()
                break
            time.sleep(cook_time)
            with lock:
                served[name] = served.get(name, 0) + 1
            q.task_done()

    t0 = time.perf_counter()
    chefs = [threading.Thread(target=cook, name=f"요리사{i}") for i in range(1, chef_count + 1)]
    for c in chefs:
        c.start()
    for i in range(1, order_count + 1):
        q.put(f"주문{i}")
    q.join()
    for _ in chefs:
        q.put(None)
    for c in chefs:
        c.join()
    return time.perf_counter() - t0, served


def scenario2_change_settings() -> None:
    print("\n▶ 시나리오 2: 같은 코드, 요리사 수만 바꾸기 (주문 9개, 요리 0.3초)")
    for chef_count, order_count in [(1, 9), (3, 9), (4, 9), (5, 9), (9, 9)]:
        elapsed, served = run_kitchen(chef_count, order_count)
        dist = ", ".join(f"{n}:{c}" for n, c in sorted(served.items()))
        print(f"  요리사 {chef_count}명 → {elapsed:.2f}초  ({dist})")


# =====================================================================
#  시나리오 3. 큐 2개 → 접수 → 요리 → 서빙 (파이프라인)
# =====================================================================
#  요리사는 "주문 큐의 소비자"이면서 동시에 "서빙 큐의 생산자".
#  종료 신호는 앞 단계부터 순서대로 전달한다: 요리사 종료 확인 → 서빙 담당에게 None.
def scenario3_pipeline() -> None:
    print("\n▶ 시나리오 3: 접수 → [주문 큐] → 요리 → [서빙 큐] → 서빙")
    order_q: queue.Queue = queue.Queue()
    serve_q: queue.Queue = queue.Queue()

    def cook() -> None:
        name = threading.current_thread().name
        while True:
            order = order_q.get()
            if order is None:
                break
            time.sleep(0.3)                          # 요리
            print(f"  🍳 {name}: {order} 조리 완료")
            serve_q.put(order)                       # 서빙 큐에 생산

    def waiter() -> None:
        while True:
            dish = serve_q.get()
            if dish is None:
                break
            time.sleep(0.1)                          # 서빙
            print(f"  🍽  서빙: {dish}")

    chefs = [threading.Thread(target=cook, name=f"요리사{i}") for i in range(1, 3)]
    w = threading.Thread(target=waiter, name="서빙")
    for t in (*chefs, w):
        t.start()

    for i in range(1, 7):                            # 생산자: 주문 접수
        order_q.put(f"주문{i}")
        print(f"  📝 접수: 주문{i}")
    for _ in chefs:
        order_q.put(None)                            # 1단계 종료: 요리사 수만큼
    for c in chefs:
        c.join()                                     # 요리가 다 끝난 뒤에야
    serve_q.put(None)                                # 2단계 종료: 서빙 담당에게
    w.join()


for scenario in (scenario1_bounded_queue, scenario2_change_settings, scenario3_pipeline):
    t0 = time.perf_counter()
    scenario()
    print(f"  ⏱ {time.perf_counter() - t0:.2f}초")
