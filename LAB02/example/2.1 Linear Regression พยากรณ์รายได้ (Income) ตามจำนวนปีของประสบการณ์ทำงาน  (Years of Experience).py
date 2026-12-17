import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from matplotlib import font_manager as fm

font_name = 'TH Sarabun New'
plt.rcParams['font.family'] = font_name
plt.rcParams['axes.unicode_minus'] = False

# 1. เตรียมข้อมูล
data = {
    'YearsExperience': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Income': [25000, 30000, 35000, 40000, 45000, 50000, 55000, 60000, 65000, 70000]
}
df = pd.DataFrame(data)

# 2. แยก x (คุณลักษณะ) และ y (เป้าหมาย)
# x ต้องเป็น 2D Array/DataFrame
x = df[['YearsExperience']]
y = df['Income']

# 3. สร้างโมเดล LinearRegression และฝึก
model = LinearRegression()
model.fit(x , y)

# 4. วิเคราห์และแสดงผลลัพธ์ของโมเดล
# 4.1 ทำนายคำในชุดข้อมูลเดิม
df['Predicted'] = model.predict(x)

# 4.2 คำนวณความแม่นยำ
r2 = r2_score(y, df['Predicted'])

# 4.3 ตั้งค่าสัมประสิทธ์
# Intercept (ค่าคงที่ c) : รายได้เริ่มต้นเมื่อประสบการณ์เป็น 0
intercept = model.intercept_
# Coefficient (ค่าความชัน m) : รายได้ที่เพิ่มขึ้นต่อ 1 ปีประสบการณ์
coefficient = model.coef_[0]

print(" --- ผลการวิเคราะห์ Linear Regression --- ")
print(f"สมการโมเดล: Y (รายได้) = {coefficient:,.2f} * X (ประสบการณ์) + {intercept:,.2f}")
print(f"ความแม่นยำ (R-squared): {r2:.4f}")
print(f"ค่าสัมประสิทธิ์ (Coefficient): {coefficient:,.2f} บาท/ปี")
print(f"ค่าคงที่ (Intercept): {intercept:,.2f} บาท")

# 5. แสดงผลกราฟ
plt.figure(figsize=(10, 6))
plt. scatter(x, y, color='blue', label='รายได้จริง ' , s=80, alpha=0.7)
plt.plot(x, df['Predicted'], color='red', label=f'เส้นทำนาย (R2={r2:.4f})', linewidth=2)

plt.xlabel('ประสบการณ์ทำงาน (ปี)', fontsize=14)
plt.ylabel('รายได้ (บาท)', fontsize=14)
plt.title('การวิเคราะห์ความสัมพันธ์ระหว่างประสบการณ์และรายได้', fontsize=16)
plt.legend(fontsize=10)
plt.grid(True, linestyle=':', alpha=0.6)
plt.show()

# 6. ทำนายรายได้จากประสบการณ์ทำงาน 5 ปี (Forecasting)
experience_new = np. array([[5]])
predicted_income = model.predict(experience_new)

print("\n --- ผลการทำนาย --- ")
print(f"รายได้ที่คาดว่าจะได้รับเมื่อมีประสบการณ์ {experience_new[0][0]} ปี: {predicted_income[0]:,.2f} บาท")