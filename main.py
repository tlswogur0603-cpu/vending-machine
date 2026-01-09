import json
import tkinter as tk
from tkinter import messagebox

상품목록 = []

for i in range(1, 51):
    새상품 = {
        "id": 100 + i,
        "name": f"테스트음료_{i}",
        "가격": 1000 + (i * 10),
        "재고": 10
    }
    상품목록.append(새상품)

print(f"생성된 상품 개수: {len(상품목록)}")