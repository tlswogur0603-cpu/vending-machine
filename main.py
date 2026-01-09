import json
import tkinter as tk
from tkinter import messagebox
import random

상품목록 = []

for i in range(1, 51):
    재고_랜덤 = random.randint(0, 10)
    새상품 = {
        "id": 100 + i,
        "name": f"테스트음료_{i}",
        "가격": random.randrange(1000, 10000, 100),
        "재고": 재고_랜덤
    }
    상품목록.append(새상품)

print(f"생성된 상품 개수: {len(상품목록)}")

def 데이터_저장(보낼데이터):
    with open("데이터.json", "w", encoding="utf-8") as 파일:
        json.dump(보낼데이터, 파일, indent=4, ensure_ascii=False)
    print("파일 저장 완료!")

데이터_저장(상품목록)