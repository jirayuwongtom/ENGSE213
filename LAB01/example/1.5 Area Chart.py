import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager as fm

font_name = 'TH Sarabun New'
plt.rcParams['font.family'] = font_name
plt.rcParams['axes.unicode_minus'] = False
#--------------------------------------------------------
# 1. เตรียมข้อมูล
# ข้อมูลแกน X
months = np.array(['ม.ค.', 'ก.พ.', 'มี.ค.', 'เม.ย.', 'พ.ค.', 'มิ.ย.'])
# ข้อมูลแกน Y (เช่น จำนวนผู้ใช้งาน)
users = np.array([100, 120, 150, 180, 160, 200])

# สร้าง Area chart
plt.figure(figsize=(10 , 6))

# ใช้ plt.fill_between() เพื่อสร้าง Area chart
# โดยจะถมสีในพื้นที่ระหว่างข้อมูล 'users' กับ แกน X (ค่า y=0)
plt.fill_between(
    months,
    users,
    color='green',
    alpha=0.4,
    label='จำนวนผู้ใช้งาน'
)

# เพื่มเส้น Line chart ทับไปด้านบนเพื่อเน้นแนวโน้ม
plt.plot(months , users , color='green' , linewidth=2 , marker='o')

# 3. เพิ่มรายละเอียดให้กับกราฟ
plt.title('แนวโน้มจำนวนผู้ใช้งานรายเดือน', fontsize=18)
plt.xlabel('เดือน', fontsize=16)
plt.ylabel('จำนวนผู้ใช้งาน (คน)', fontsize=16)
plt.grid(axis='y', linestyle='--', alpha=0.7)   # เพิ่มเส้น Grid บนแกน Y
plt.ylim(0, max(users) * 1.2)      # กำหนดขีดจำกัดของแกน Y

plt.legend()
plt.tight_layout()

# 4. แสดงกราฟ
plt.show()