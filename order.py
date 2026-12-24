# 쇼핑몰 주문 처리기
# TODO를 1번부터 순서대로 채워 보세요. 자세한 설명은 문제.md에 있습니다.

products = {
    "키보드": {"price": 30000, "stock": 5},
    "마우스": {"price": 15000, "stock": 3},
    "모니터": {"price": 200000, "stock": 2},
    "이어폰": {"price": 50000, "stock": 4},
}

orders = [
    {"id": 1, "name": "철수", "items": {"키보드": 1, "마우스": 2}},
    {"id": 2, "name": "영희", "items": {"모니터": 1}},
    {"id": 3, "name": "민수", "items": {"마우스": 2, "이어폰": 1}},
    {"id": 4, "name": "철수", "items": {"이어폰": 2}},
    {"id": 5, "name": "지수", "items": {"모니터": 2, "키보드": 1}},
    {"id": 6, "name": "영희", "items": {"키보드": 2, "마우스": 1}},
]

print("\n=== 1. 주문별 금액 ===")
# TODO 1. 주문마다 금액(가격 x 수량의 합)을 구해 출력하세요.

for order in orders:
    print(f"{order['id']}번 주문: ",end="")
    total_item_price = 0
    for name in order["items"]:
        total_item_price += products[name]['price'] * order["items"][name]
    print(f"{total_item_price}원")

print("\n=== 2. 할인 적용 ===")
# TODO 2. 주문 금액이 100,000원 이상이면 10% 할인한 금액을,
#         아니면 원래 금액을 출력하세요.

for order in orders:
    print(f"{order['id']}번 주문: ",end="")
    total_item_price = 0
    for name in order["items"]:
        total_item_price += products[name]['price'] * order["items"][name]
    if total_item_price >= 100000:
        total_item_price -= total_item_price // 10
    print(f"{total_item_price}원")


print("\n=== 3. 상품별 주문 수량 ===")
counts = {}  # 예: {"키보드": 4, ...}
# TODO 3. 상품별로 주문된 수량을 모두 더해 counts에 저장하고 출력하세요.

for order in orders:
    total_item_amount = 0
    for name in order['items']:
        if name not in counts:
            counts[name] = 0
            total_item_amount = order["items"][name]
            counts[name] = total_item_amount
        elif name in counts:
            counts[name] += order["items"][name]

for product in products.keys():
    print(f"{product}: ", end="")
    print(f"{counts[product]}개")  



print("\n=== 4. 고객별 총 주문액 ===")
totals = {}  # 예: {"철수": 160000, ...}
# TODO 4. 고객별로 주문 금액(할인 전)을 모두 더해 totals에 저장하고 출력하세요.

for order in orders:
    total_item_price = 0

    for name in order["items"]:
            total_item_price += products[name]['price'] * order["items"][name]

    if order["name"] not in totals:
        totals[order["name"]] = 0
        totals[order["name"]] = total_item_price
    elif order["name"] in totals:

        totals[order["name"]] += total_item_price

for name in totals.keys():
    print(f"{name}: {totals[name]}원")

print("\n=== 5. 주문액 순위 ===")
ranked = []  # 이미 순위를 출력한 고객 이름
# TODO 5. totals를 이용해 총 주문액이 큰 순서로 고객을 출력하세요.

for ranking in range(1,len(totals)+1):
    now_ranker = None # 현재 최상위 랭커를 담을 변수.
    for name in totals: # totals를 다 돌며 비교하기
        if name in ranked: # 이미 ranked에 이름이 있는 경우, 다음 경우로 넘어감, 즉 위 for문으로 돌아가 다음 순서로 넘어감
            continue

        if now_ranker is None or totals[name] > totals[now_ranker]: # 가장 처음 경우 또는
            now_ranker = name
    ranked.append(now_ranker)

    print(f"{ranking}위 {now_ranker}: {totals[now_ranker]}원")

print("\n=== 6. 주문 처리 ===")
# TODO 6. 1번 주문부터 재고를 확인하며 처리하세요.
#         모든 상품의 재고가 충분하면 재고를 줄이고 "성공"을,
#         하나라도 부족하면 재고를 그대로 두고 "취소"를 출력하세요.


print("\n=== 7. 남은 재고 ===")
# TODO 7. 주문 처리가 끝난 뒤 상품별로 남은 재고를 출력하세요.
