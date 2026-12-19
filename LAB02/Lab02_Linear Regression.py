import numpy as np
import cv2
import os
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error , r2_score
from matplotlib import font_manager as fm
import kagglehub
import zipfile
import glob
import pandas as pd

font_name = 'TH Sarabun New'
plt.rcParams['font.family'] = font_name
plt.rcParams['axes.unicode_minus'] = False

# ส่วนการตั้งค่าชุดข้อมูล
KAGGLE_DATASET = "mypapit/mangomassnet552-dataset"
IMAGE_SIZE = 128
SAMPLE_LIMIT = 500
SUBDIR = "images"  

# 1. ดาวน์โหลดและเตรียมข้อมูลจาก Kaggle Hub (Global)
print(f"กำลังดาวน์โหลดชุดข้อมูล {KAGGLE_DATASET} จาก Kaggle Hub ... ")
try:
    # ดาวน์โหลดไฟล์ .zip ของชุดข้อมูล
    download_path = kagglehub.dataset_download(KAGGLE_DATASET)
    print(f"ดาวน์โหลดสำเร็จ. พาธหลัก: {download_path}")
    # พาธของไฟล์ .zip
    zip_file_path = os.path.join(download_path, os.listdir(download_path)[0])
    # พาธที่เก็บรูปภาพทั้งหมด
    image_dir = os.path.join(download_path, SUBDIR)
    # 1.1 แตกไฟล์ (Unzip) หากยังไม่ได้ทำ
    if not os.path.exists(image_dir):
        print(f"กำลังแตกไฟล์ไปยัง: {image_dir}...")
        with zipfile.ZipFile(zip_file_path, 'r') as zip_ref:
            zip_ref.extractall(download_path)
        print("แตกไฟล์สำเร็จ.")
    # อ่านตารางมวล: no = ชื่อไฟล์ภาพ, weight = มวล (กรัม)    
    df = pd.read_csv(os.path.join(download_path, "Harumanis_mango_weight.csv"))
    mass_map = dict(zip(df["no"].astype(str).str.strip(), df["weight"]))

except Exception as e:
    print(f"เกิดข้อผิดพลาดในการดาวน์โหลด/แตกไฟล์: {e}")
    exit()

# 2. โหลดและเตรียมข้อมูล
images = []
mass_labels = []
# ใช้ glob เพื่อหาไฟล์ทั้งหมดในโฟลเดอร์ images
file_paths = glob.glob(os.path.join(image_dir, '*.jpg'))

print(f"กำลังโหลดภาพตัวอย่างสูงสุด {SAMPLE_LIMIT} ภาพจาก {len(file_paths)} ไฟล์ที่พบ...")
count = 0
for path in file_paths:
    if count >= SAMPLE_LIMIT:
        break
    filename = os.path.basename(path)
    if filename not in mass_map:
        continue
    img = cv2.imread(path)
    if img is None:
        continue
    mass_labels.append(float(mass_map[filename]))
    # resize และ normalize
    img = cv2.resize(img, (IMAGE_SIZE, IMAGE_SIZE))
    img = img / 255.0
    images.append(img.flatten())
    count += 1

# (ส่วนที่เหลือของโค้ดทำซ้ำเดิม)
# แปลงเป็น NumPy Array
x = np.array(images)
y = np.array(mass_labels) * 1000

print(f"โหลดข้อมูลสำเร็จ: {len(x)} ภาพ")

if len(x) == 0:
    print("ไม่มีข้อมูลภาพที่ใช้งานได้ (อาจต้องตรวจสอบชื่อไฟล์ในโฟลเดอร์ images)")
    exit()

# 3. แบ่งชุดข้อมูล train/test
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

# 4. เทรนโมเดล Linear Regression
print("กำลังเทรนโมเดล Linear Regression...")
model = LinearRegression()
model.fit(x_train, y_train)
print("เทรนเสร็จแล้ว")

# 5. ทำนายและประเมินผลลัพธ์
y_pred = model.predict(x_test)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print("\n--- ผลการประเมินประสิทธิภาพโมเดล ---")
print(f"ค่าความผิดพลาดเฉลี่ยสัมบูรณ์ (MAE): {mae:.1f} กรัม")
print(f"[R2] ความแม่นยำของโมเดล (R-squared): {r2:.4f}")

# 6. แสดงภาพพร้อมผลทำนายโดยใช้ Matplotlib
num_display = min(10, len(x_test))
fig, axes = plt.subplots(2, num_display // 2, figsize=(15, 6))
fig.suptitle(f"ผลการทำนายน้ำหนักมะม่วงด้วย Linear Regression (MAE: {mae:.1f} กรัม)", fontsize=16)
axes = axes.flatten()
for i in range(num_display):
    img = x_test[i].reshape(IMAGE_SIZE, IMAGE_SIZE, 3)
    img = (img * 255).astype(np.uint8)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    actual = y_test[i]
    predicted = y_pred[i]
    error = abs(actual - predicted)
    axes[i].imshow(img_rgb)
    axes[i].set_title(f"ทำนาย: {predicted:.0f} กรัม\nน้ำหนักจริง: {actual:.0f} กรัม (ผิดพลาด: {error:.0f} กรัม)", fontsize=14)
    axes[i].axis('off')

plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.show()