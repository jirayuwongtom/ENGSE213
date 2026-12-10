import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager as fm       # ต้อง import ตัวจัดการ font มาด้วย

# 1. ค้นหา font ไทยที่มีอยู่ในระบบ
font_name = 'TH Sarabun New'

# 2. ตั้งค่า font ให้ matplotlib
plt.rcParams['font.family'] = font_name
# ต้องตั้งค่า unicode_minus เป็น False เพื่อให้เครื่องหมายลบแสดงผลถูกต้อง
plt.rcParams['axes.unicode_minus'] = False

#--------------------------------------------------------
# 1. เตรียมข้อมูล
categories = ['ผลไม้' , 'ผัก' , 'เนื้อสัตว์' , 'นม' , 'ขนมปัง']
values = [25 , 40 , 30 , 15 , 35]

# 2. สร้าง Bar chart
plt.figure(figsize=(10 , 6))    # กำหนดขนาดกราฟ
# สร้าง bar chart ในแนวตั้ง
plt.bar(categories , values , color='red' , width=0.7 , edgecolor='black' , alpha=0.8)

# 3. เพิ่มรายละเอียดให้กับกราฟ
plt.title('ยอดขายสินค้าแต่ละประเภท', fontsize=18)      # เพิ่มชื่อกราฟ
plt.xlabel('ประเภทสินค้า', fontsize=16)               # เพิ่มชื่อแกน x
plt.ylabel('ยอดขาย (หน่วย)', fontsize=16)            # เพิ่มชื่อแกน y
plt.ylim(0, max(values) * 1.1)                      # กำหนดขีดจำกัดของแกน y ให้สูงกว่าค่าสูงสุดเล็กน้อย
plt.grid(axis='y', linestyle='--', alpha=0.6)       # เพิ่มเส้น Grid เฉพาะแกน y

# เพิ่มป้ายกำกับคำบน Bar แต่ละอัน
for i, value in enumerate(values):
    plt.text(i, value + 1, str(value), ha='center', va='bottom', fontsize=16)
    plt.xticks(fontsize=16)
# ปรับแต่ง layout ให้สวยงาม
plt.tight_layout()

# 4. แสดงกราฟ
plt.show()