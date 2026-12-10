import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager as fm

font_name = 'TH Sarabun New'
plt.rcParams['font.family'] = font_name
plt.rcParams['axes.unicode_minus'] = False
#--------------------------------------------------------
# 1. เตรียมข้อมูล
categories = ['Q1' , 'Q2' , 'Q3' , 'Q4']    # กลุ่มหลัก (แกน X)
x = np.arange(len(categories))              # ตำแหน่งตัวเลขสำหรับกลุ่มหลัก
width = 0.25                                # ความกว้างของแต่ละแท่ง

# ข้อมูลสำหรับแต่ละซีรีส์
sales_A = [150, 180, 220, 250]
sales_B = [120, 150, 190, 210]
sales_C = [100, 130, 170, 200]

# 2. สร้าง Group Bar Chart
plt.figure(figsize=(12, 7))

# แท่งที่ 1 (สินค้า A): เลื่อนตำแหน่งไปทางซ้ายของจุดศูนย์กลางของกลุ่ม
rects1 = plt.bar(x - width, sales_A, width, label='สินค้า A', color='#4CAF50')
# แท่งที่ 2 (สินค้า B) : อยู่ตรงกลางจุดศูนย์กลางของกลุ่ม
rects2 = plt.bar(x, sales_B, width, label='สินค้า B', color='#2196F3')
# แท่งที่ 3 (สินค้า C) : เลื่อนตำแหน่งไปทางขวาของจุดศูนย์กลางของกลุ่ม
rects3 = plt.bar(x + width, sales_C, width, label='สินค้า C', color='#FF9800')

# 3. เพิ่มรายละเอียดให้กับกราฟ
plt.title('ยอดขายรายไตรมาส : เปรียบเทียบ 3 สินค้า', fontsize=18)
plt.xlabel('ไตรมาส', fontsize=16)
plt.ylabel('ยอดขาย (ล้านบาท)', fontsize=16)
plt.xticks(fontsize=16)

# กำหนดให้ป้ายแกน X เป็นชื่อไตรมาส
plt.xticks(x, categories)
plt.legend(fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.ylim(0, max(sales_A) * 1.2)     # ปรับขีดจำกัดแกน Y ให้มีพื้นที่ด้านบน

plt.tight_layout()

# 4. แสดงกราฟ
plt.show()