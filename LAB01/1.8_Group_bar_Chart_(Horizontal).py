import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager as fm

font_name = 'TH Sarabun New'
plt.rcParams['font.family'] = font_name
plt.rcParams['axes.unicode_minus'] = False
#--------------------------------------------------------
# 1. เตรียมข้อมูล
# กลุ่มหลัก (แกน Y)
groups = ['ห้อง A' , 'ห้อง B' , 'ห้อง C' , 'ห้อง D']
y = np.arange(len(groups))  # ตำแหน่งตัวเลขสำหรับกลุ่มหลัก
height = 0.25               # ความสูงของแต่ละแท่ง

# ข้อมูลสำหรับแต่ละซีรีส์
math_scores = [75, 88, 70, 92]
science_scores = [80, 85, 75, 90]
english_scores = [70, 82, 65, 88]

# 2. สร้าง Group Bar Chart แนวนอน
plt.figure(figsize=(10, 7))

# แท่งที่ 1 (คณิต): เลื่อนตำแหน่งขึ้นไปด้านบนของจุดศูนย์กลางของกลุ่ม
rects1 = plt.barh(y + height, math_scores, height, label='คณิตศาสตร์', color='skyblue')

# แท่งที่ 2 (วิทย์) : อยู่ตรงกลางจุดศูนย์กลางของกลุ่ม
rects2 = plt.barh(y, science_scores, height, label='วิทยาศาสตร์', color='lightcoral')

# แท่งที่ 3 (อังกฤษ) : เลื่อนตำแหน่งลงมาด้านล่างของจุดศูนย์กลางของกลุ่ม
rects3 = plt.barh(y - height, english_scores, height, label='ภาษาอังกฤษ', color='lightgreen')

# 3. เพิ่มรายละเอียดให้กับกราฟ
plt.title('คะแนนเฉลี่ย 3 วิชาของแต่ละห้อง' , fontsize=18)
plt.xlabel('คะแนนเฉลี่ย', fontsize=16)
plt.ylabel('ห้องเรียน', fontsize=16)
plt.xticks(fontsize=16)
plt.yticks(fontsize=16)

# กำหนดให้ป้ายแกน Y เป็นชื่อห้องเรียน
plt.yticks(y, groups)
plt.legend(fontsize=12, loc='lower right')
plt.grid(axis='x', linestyle='--', alpha=0.6)   # Grid ต้องอยู่บนแกน X
plt.xlim(0, max(math_scores) * 1.1) # ปรับขีดจำกัดแกน X ให้มีพื้นที่ด้านขวา

plt.tight_layout()

# แสดงกราฟ
plt.show()