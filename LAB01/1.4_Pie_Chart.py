import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager as fm

font_name = 'TH Sarabun New'
plt.rcParams['font.family'] = font_name
plt.rcParams['axes.unicode_minus'] = False
#--------------------------------------------------------
# 1. เตรียมข้อมูล
labels = ['Apple' , 'Samsung' , 'Huawei' , 'Xiaomi' , 'อื่นๆ']
sizes = [30 , 25 , 15 , 20 , 10]    # สัดส่วนหรือเปอร์เซ็นต์ (รวมกันเป็น 100 หรือไม่ก็ได้)
# สีสำหรับแต่ละส่วน
colors = ['#ff9999' , '#66b3ff' , '#99ff99' , '#ffcc99' , '#c2c2f0']

# สร้าง Pie chart
plt.figure(figsize=(9 , 9))
plt.pie(
    sizes,
    labels=labels,      # ป้ายกำกับสำหรับแต่ละส่วน
    colors=colors,      # สีของแต่ละส่วน
    autopct='%1.1f%%',  # รูปแบบการแสดงผลเปอร์เซ็นต์ (ทศนิยม 1 ตำแหน่ง)
    startangle=90,      # จุดเริ่มต้นของวงกลม (90 องศาคือขึ้นไปด้านบน)
    pctdistance=0.5,    # ระยะห่างของข้อความเปอร์เซ็นต์จากจุดศูนย์กลาง
    wedgeprops={'edgecolor': 'black' , 'linewidth': 1},  # กำหนดขอบของแต่ละส่วน
    textprops={'fontsize': 20}  # กำหนดขนาดฟอนต์ของป้ายกำกับและเปอร์เซ็นต์
)  

# 3. เพิ่มรายละเอียดให้กับกราฟ
plt.title('ส่วนแบ่งตลาดสมาร์ทโฟน', fontsize=18)
plt.axis('equal' )  # ทำให้วงกลมเป็นวงกลมที่สมบูรณ์ (ไม่ใช่รูปไข่)

plt.tight_layout()

# 4. แสดงกราฟ
plt.show()