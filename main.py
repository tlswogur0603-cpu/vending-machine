import json
import tkinter as tk
from tkinter import messagebox
import random
# 파트 1: 초기 설정 및 전역 변수
product_list = []
# 파트 2: 상품 데이터 생성 로직
for i in range(1, 51):
    
    random_stock = random.randint(0, 10)
    new_product = {
        "id": 100 + i,
        "name": f"테스트음료_{i}",
        "가격": random.randrange(1000, 10000, 100), 
        "재고": random_stock
    }
    product_list.append(new_product)

print(f"생성된 상품 개수: {len(product_list)}")
# 파트 3: 파일 입출력 기능  
def save_data(data_to_save):
    with open("데이터.json", "w", encoding="utf-8") as f:
        json.dump(data_to_save, f, indent=4, ensure_ascii=False)
    print("파일 저장 완료!")
# 파트 4: 프로그램 실행
save_data(product_list)
# 파트 5: 자판기 앱 UI 클래스 (GUI)
class VendingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Vending_Talk")
        self.root.geometry("900x600")

        self.products = product_list
        self.create_ui()

    def create_ui(self):
        self.vending_frame = tk.Frame(self.root, relief="solid", bd=1)
        self.vending_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        tk.Label(self.vending_frame, text="음료 목록", font=("맑은 고딕", 14, "bold")).pack(pady=10)

        self.feed_frame = tk.Frame(self.root, bg="#f8f9fa", relief="solid", bd=1)
        self.feed_frame.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        tk.Label(self.feed_frame, text="SNS 실시간 피드", font=("맑은고딕", 14, "bold"), bg="#f8f9fa").pack(pady=10)

if __name__ == "__main__":
    root = tk.Tk()
    app = VendingApp(root)
    root.mainloop()