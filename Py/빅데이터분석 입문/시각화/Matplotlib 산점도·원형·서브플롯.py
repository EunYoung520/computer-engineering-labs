# 2026-12-01 | Matplotlib 데이터 시각화
# 설치: python -m pip install matplotlib

import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["Malgun Gothic"]
plt.rcParams["axes.unicode_minus"] = False

# 1. 산점도: 공부 시간과 점수
study_hours = [1, 2, 3, 4, 5, 6, 7, 8]
scores = [45, 50, 48, 62, 68, 72, 78, 85]

plt.figure()
plt.scatter(study_hours, scores, color="red")
plt.xlabel("공부 시간(시간)")
plt.ylabel("점수")
plt.title("공부 시간과 점수")
plt.grid(alpha=0.3)
plt.show()

# 2. 산점도의 크기 및 투명도 설정
plt.figure()
plt.scatter(study_hours, scores, s=80, color="red", alpha=0.6)
plt.xlabel("공부 시간(시간)")
plt.ylabel("점수")
plt.show()

# 3. 원형 그래프: 지출 구성
categories = ["식비", "교통비", "주거비", "기타"]
expenses = [30, 15, 40, 15]

plt.figure(figsize=(6, 6))
plt.pie(expenses, labels=categories, autopct="%.1f%%", startangle=90)
plt.title("지출 구성")
plt.axis("equal")
plt.show()

# 4. 다중 그래프: 월별 매출 및 제품별 판매량
month = [1, 2, 3, 4, 5, 6]
sales = [120, 150, 135, 180, 210, 195]
products = ["A", "B", "C", "D"]
quantities = [35, 50, 28, 42]

fig, axes = plt.subplots(1, 2, figsize=(10, 4))

axes[0].plot(month, sales, marker="o")
axes[0].set_title("Monthly Sales")
axes[0].set_xlabel("Month")
axes[0].set_ylabel("Sales(만 원)")

axes[1].bar(products, quantities, color="teal")
axes[1].set_title("Product Sales")
axes[1].set_xlabel("Product")
axes[1].set_ylabel("Units Sold")

plt.tight_layout()
fig.savefig("month_sales.png", dpi=150, bbox_inches="tight")
plt.show()
