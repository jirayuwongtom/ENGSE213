import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager as fm

font_name = 'TH Sarabun New'
plt.rcParams['font.family'] = font_name
plt.rcParams['axes.unicode_minus'] = False
#--------------------------------------------------------
# 1. เตรียมข้อมูล
# ข้อมูลแกน X
study_hours = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
# ข้อมูลแกน Y
exam_score = np.array([55, 60, 65, 70, 75, 80, 85, 90, 95, 100])

# 2. สร้าง Scatter Plot
plt.figure(figsize=(10 , 6))

# สร้างจุด Scatter Plot
plt.scatter(
    study_hours,
    exam_score,
    color='blue',
    s=100,                  # กำหนดขนาดของจุด
    alpha=0.7,              # กำหนดความโปร่งใส
    edgecolors='black',     # กำหนดขอบของจุด
    label='ข้อมูลนักเรียน'
)

# 3. เพิ่มรายละเอียดให้กับกราฟ
plt.title('ความสัมพันธ์ระหว่างชั่วโมงเรียนกับคะแนนสอบ' , fontsize=18)
plt.xlabel ('ชั่วโมงเรียนต่อสัปดาห์', fontsize=16)
plt.ylabel('คะแนนสอบ (เต็ม 100)', fontsize=16)
plt.grid(True, linestyle='--', alpha=0.6)

# ตัวอย่างการใส่คำอธิบายเพิ่มเติม
plt.annotate(
    'จุดข้อมูลสูงสุด' ,
    xy=(10, 100),
    xytext=(8, 50),
    arrowprops=dict(facecolor='black', shrink=0.05, width=1, headwidth=8),
    fontproperties=fm.FontProperties(family=font_name),     # ต้องกำหนดฟอนต์สำหรับ annotate ด้วย
    fontsize=16
)

plt.legend()
plt.tight_layout()

# 4. แสดงกราฟ
plt.show()