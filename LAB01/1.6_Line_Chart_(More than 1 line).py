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

# ข้อมูลสำหรับแต่ละเส้น
sales_product_A = np.array([100 , 120 , 150 , 130 , 160 , 180])     #ยอดขายสินค้า A
sales_product_B = np.array([80 , 90 , 110 , 100 , 120 , 140])       #ยอดขายสินค้า B
sales_product_C = np.array([110 , 100 , 130 , 150 , 140 , 170])     #ยอดขายสินค้า C

# 2. สร้าง line chart
plt.figure(figsize=(12 , 7))

# เส้นที่ 1 สินค้า A
plt.plot(months , sales_product_A,
         marker='o' , linestyle='-' , color='orange' , linewidth=2 , label='สินค้า A')
# เส้นที่ 2 สินค้า B
plt.plot(months , sales_product_B,
         marker='o' , linestyle='--' , color='pink' , linewidth=2 , label='สินค้า B')
# เส้นที่ 3 สินค้า C
plt.plot(months , sales_product_C,
         marker='o' , linestyle='-.' , color='teal' , linewidth=2 , label='สินค้า C')

# 3. เพื่มรายละเอียดให้กราฟ
plt.title('ยอดขายสินค้า A , B , C รายเดือน' , fontsize=18)
plt.xlabel('เดือน' , fontsize=16)
plt.ylabel('ยอดขาย (หน่วย)' , fontsize=16)
plt.grid(True , linestyle=':' , alpha=0.7)  # เพื่มเส้น grid
plt.xticks(months , fontsize=16)            # กำหนดให้แสดงชื่อเดือนทั้งหมดบนแกน X
#  กำหนดค่าบนแกน Y
plt.yticks(np.arange(0 , max(sales_product_A.max() , sales_product_B.max() , sales_product_C.max()) + 30 , 20))

plt.legend(fontsize=16 , loc='upper left')  # แสดงคำอธิบาย (legend) และกำหนดตำแน่ง
plt.tight_layout()  # ปรับแต่ง layout

# แสดงกราฟ
plt.show()