import matplotlib.pyplot as plt
import numpy as np

# 1. เตรียมข้อมูล
# สร้างข้อมูบตัวอย่างสำหรับแกน X (เช่น เวลา , เดือน , ปี)
x = np.array([1 , 2 , 3 , 4 , 5 , 6 , 7])

# สร้างข้อมูลตัวอย่างสำหรับแกน Y (เช่น ยอดขาย , อุณหภูมิ , จำนวนผู้เข้าชม)
y = np.array([10 , 15 , 7 , 12 , 20 , 18 , 25])

# 2. สร้าง Line Chart
# กำหนดขนาดของกราฟ (กว้าง , สูง)
plt.figure(figsize=(8 , 5))
plt.plot(x , y , marker='h' , linestyle='-' , color='green' , linewidth=2 , label='Daily sales')

# 3. เพิ่มรายละเอียดให้กับกราฟ
plt.title('Graph showing daily sales', fontsize=16)     # เพิ่มชื่อกราฟ
plt.xlabel('Day', fontsize=12)                          # เพิ่มชื่อแกน X
plt.ylabel('Sales', fontsize=12)                        # เพิ่มชื่อแกน Y
plt.grid(True, linestyle='--', alpha=0.7)               # เพิ่มเส้น Grid
plt.xticks(x)                                           # กำหนดให้แสดงค่า x ทุกจุดข้อมูล
plt.legend()                                            # แสดงคำอธิบาย (label) ของเส้นกราฟ
plt.tight_layout()                                      # ปรับแต่ง layout ให้สวยงาม

# 4. แสดงกราฟ
plt.show()