import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from matplotlib import font_manager as fm

font_name = 'TH Sarabun New'
plt.rcParams['font.family'] = font_name
plt.rcParams['axes.unicode_minus'] = False

data = {
'Area': [50, 70, 80, 100, 60, 90],
'Bedrooms': [1, 2, 3, 3, 2, 3],
'Age': [10, 5, 3, 1, 15, 7],
'Price': [1000000, 1500000, 1800000, 2200000, 1200000, 2000000]
}

df = pd.DataFrame(data)

x = df[['Area' , 'Age']]
y = df['Price']

model = LinearRegression()
model.fit(x,y)

intercept = model.intercept_
coef_area = model.coef_[0]
coef_age = model.coef_[1]

y_pred = model.predict(x)
r2 = r2_score(y, y_pred)

print(" --- ผลการวิเคราะห์ Multiple Linear Regression (Area, Age) --- ")
print(f"สมการโมเดล: Price = ({coef_area:,.2f} * Area) + ({coef_age:,.2f} * Age) + ({intercept:,.2f})")
print(f"ความแม่นยำ (R-squared): {r2:.4f}")
print(f"อัตราส่วนราคาต่อพื้นที่ (Area Coeff.): {coef_area:,.2f} บาท/ตร.ม.")
print(f"ผลกระทบต่อราคาต่ออายุ (Age Coeff.): {coef_age:,.2f} บาท/ปี")
print(f"ราคาฐานเริ่มต้น (Intercept): {intercept:,.2f} บาท")

# --- 5. สร้างกราฟ 3 มิติ (แสดงจุดข้อมูลจริงและพื้นผิวการถดถอย) ---
fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(111, projection='3d')

# 5.1 จุดข้อมูลจริง
ax.scatter(df[ 'Area' ], df[ 'Age' ], y, c='blue', s=80, label='ราคาจริง ' )

# 5.2 สร้างพื้นผิวของเส้นถดถอย (Regression Plane)
# สร้าง Grid สำหรับ Area และ Age
area_range = np.linspace(df['Area'].min(), df['Area'].max(), 10)
age_range = np.linspace(df['Age'].min(), df['Age'].max(), 10)
area_grid, age_grid = np.meshgrid(area_range, age_range)

input_grid = np.c_[area_grid.ravel(), age_grid.ravel()]
price_pred_flat = model.predict(input_grid)
price_grid = price_pred_flat.reshape(area_grid.shape)

# พล็อตพื้นผิว
ax.plot_surface(area_grid, age_grid, price_grid,
                color='red', alpha=0.5, label='พื้นผิวการทำนาย ' )

ax.set_xlabel('พื้นที่ (ตร.ม.)', fontsize=12)
ax.set_ylabel('อายุบ้าน (ปี) ', fontsize=12)
ax.set_zlabel('ราคา (บาท)', fontsize=12)
ax.set_title(f'3D Multiple Linear Regression (R2={r2:.4f}): การทำนายราคาบ้าน', fontsize=14)

# สร้างจุด Dummy สำหรับ Legend ของพื้นผิว
# เนื่องจาก plot_surface ไม่สร้าง Handle สำหรับ legend โดยตรง
dummy_line = plt.plot([1], [1], [1], linestyle='-', color='red', alpha=0.5, label='พื้นผิวทำนาย' ) [0]
ax.legend([ax.collections[0], dummy_line], ['ราคาจริง', 'พื้นผิวทำนาย' ], loc='upper left')

plt.show()

# --- 6. ทำนายบ้านใหม่
new_house = np.array([[100, 10]])
predicted_price = model.predict(new_house)

print("\n --- ผลการทำนาย --- ")
print(f"ราคาที่คาดการณ์สำหรับบ้านใหม่ (พื้นที่ {new_house[0][0]} ดร.ม. อายุ {new_house[0][1]} ปี): {predicted_price[0]:,.2f} บาท")
