import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager as fm

font_name = 'TH Sarabun New'
plt.rcParams['font.family'] = font_name
plt.rcParams['axes.unicode_minus'] = False

models = np.array([
    'K-Nearest Neighbors',
    'Gradient Boosting',
    'Multi-Layer Perceptron',
    'CatBoost',
    'Logistic Regression',
    'SVM (RBF Kernel)',
    'LightGBM',
    'XGBoost',
    'Random Forest'
])

f1_score = np.array([0.8972, 0.8955, 0.8938, 0.8933, 0.8916, 0.8916, 0.8905, 0.8900, 0.8895])
roc_auc = np.array([0.9904, 0.9913, 0.9901, 0.9905, 0.9907, 0.9867, 0.9903, 0.9900, 0.9906])
pr_auc = np.array([0.8370, 0.8687, 0.8110, 0.8462, 0.8503, 0.7571, 0.8537, 0.8489, 0.8409])
mcc = np.array([0.8908, 0.8895, 0.8883, 0.8872, 0.8861, 0.8861, 0.8840, 0.8829, 0.8803])
tp = np.array([179, 180, 181, 180, 181, 181, 179, 178, 173])
fn = np.array([2, 1, 0, 1, 0, 0, 2, 3, 8])
fp = np.array([39, 41, 43, 42, 44, 44, 42, 41, 35])
tn = np.array([1794, 1792, 1790, 1791, 1789, 1789, 1791, 1792, 1798])

# Line Chart
plt.figure(figsize=(12 , 7))
plt.plot(models , f1_score ,
         marker='o' , linestyle='-' , color='red' , linewidth=2 , label='F1-Score')
plt.plot(models , roc_auc ,
         marker='o' , linestyle='--' , color='green' , linewidth=2 , label='ROC-AUC')
plt.plot(models , pr_auc ,
         marker='o' , linestyle='-.' , color='blue' , linewidth=2 , label='PR-AUC')
plt.plot(models , mcc ,
         marker='o' , linestyle=':' , color='orange' , linewidth=2 , label='MCC')

plt.title('Performance comparison of machine learning models on the testing set' , fontsize=18)
plt.xlabel('Model' , fontsize=16)
plt.ylabel('Score' , fontsize=16)
plt.grid(True , linestyle=':' , alpha=0.7)
plt.yticks(fontsize=16)

plt.legend(fontsize=16 , loc='lower right')
plt.tight_layout()

# Bar Chart
x = np.arange(len(models)) * 1.5
width = 0.25

plt.figure(figsize=(16, 7))
bar_tp = plt.bar(x - 1.5 * width , tp , width , label='TP' , color='blue')
bar_fn = plt.bar(x - 0.5 * width , fn , width , label='FN' , color='pink')
bar_fp = plt.bar(x + 0.5 * width , fp , width , label='FP' , color='red')
bar_tn = plt.bar(x + 1.5 * width , tn , width , label='TN' , color='orange')

plt.title('Performance comparison of machine learning models on the testing set' , fontsize=18)
plt.xlabel('Model' , fontsize=16)
plt.ylabel('Count' , fontsize=16)
plt.grid(True , linestyle=':' , alpha=0.7)
plt.xticks(x , models , fontsize=12)
plt.yticks(fontsize=16)

plt.bar_label(bar_tp, padding=2, fontsize=16)
plt.bar_label(bar_fn, padding=2, fontsize=16)
plt.bar_label(bar_fp, padding=2, fontsize=16)
plt.bar_label(bar_tn, padding=2, fontsize=16)

plt.legend(fontsize=16 , loc='upper left')
plt.tight_layout()

plt.show()