from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

# Tạo document
doc = Document()

# ===== TRANG BÌA =====
title = doc.add_heading('BÁO CÁO BÀI TẬP LỚN', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

subtitle = doc.add_paragraph('MÔN: LẬP TRÌNH NÂNG CAO')
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
subtitle.runs[0].font.size = Pt(16)
subtitle.runs[0].font.bold = True

doc.add_paragraph()
subject = doc.add_paragraph('ĐỀ TÀI:')
subject.alignment = WD_ALIGN_PARAGRAPH.CENTER
subject.runs[0].font.size = Pt(14)
subject.runs[0].font.bold = True

topic = doc.add_paragraph('PHÂN LOẠI ẢNH SỐ VIẾT TAY MNIST\nSỬ DỤNG MLP VÀ SVM')
topic.alignment = WD_ALIGN_PARAGRAPH.CENTER
topic.runs[0].font.size = Pt(14)
topic.runs[0].font.bold = True
topic.runs[0].font.color.rgb = RGBColor(0, 0, 255)

doc.add_paragraph()
doc.add_paragraph()

# Thông tin sinh viên (để trống cho user điền)
info = doc.add_paragraph('Sinh viên thực hiện: ................................')
info.alignment = WD_ALIGN_PARAGRAPH.CENTER
info = doc.add_paragraph('MSSV: ................................')
info.alignment = WD_ALIGN_PARAGRAPH.CENTER
info = doc.add_paragraph('Lớp: ................................')
info.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph()
doc.add_paragraph()

date_p = doc.add_paragraph('Thành phố Hồ Chí Minh, năm 2026')
date_p.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_page_break()

# ===== MỤC LỤC =====
doc.add_heading('MỤC LỤC', 1)
doc.add_paragraph('CHƯƠNG 1: TỔNG QUAN\t3')
doc.add_paragraph('1.1. Giới thiệu đề tài\t3')
doc.add_paragraph('1.2. Mục tiêu nghiên cứu\t3')
doc.add_paragraph('1.3. Phạm vi nghiên cứu\t4')
doc.add_paragraph('1.4. Ý nghĩa thực tiễn\t4')
doc.add_paragraph()
doc.add_paragraph('CHƯƠNG 2: CƠ SỞ LÝ THUYẾT\t5')
doc.add_paragraph('2.1. Tập dữ liệu MNIST\t5')
doc.add_paragraph('2.2. Mạng nơ-ron MLP (Multi-Layer Perceptron)\t5')
doc.add_paragraph('2.3. Máy vector hỗ trợ SVM (Support Vector Machine)\t6')
doc.add_paragraph('2.4. Các độ đo hiệu suất\t7')
doc.add_paragraph()
doc.add_paragraph('CHƯƠNG 3: ỨNG DỤNG VÀ THỰC NGHIỆM\t8')
doc.add_paragraph('3.1. Môi trường thực nghiệm\t8')
doc.add_paragraph('3.2. Tiền xử lý dữ liệu\t8')
doc.add_paragraph('3.3. Xây dựng mô hình MLP\t9')
doc.add_paragraph('3.4. Xây dựng mô hình SVM\t10')
doc.add_paragraph('3.5. So sánh kết quả\t11')
doc.add_paragraph('3.6. Kết luận\t12')

doc.add_page_break()

# ===== CHƯƠNG 1: TỔNG QUAN =====
doc.add_heading('CHƯƠNG 1: TỔNG QUAN', 1)

doc.add_heading('1.1. Giới thiệu đề tài', 2)
doc.add_paragraph(
    'Nhận dạng chữ viết tay là một trong những bài toán cổ điển và quan trọng trong lĩnh vực '
    'thị giác máy tính (Computer Vision) và học máy (Machine Learning). Với sự phát triển của '
    'công nghệ, việc tự động hóa quá trình nhận dạng chữ số viết tay có nhiều ứng dụng thực tế '
    'như xử lý séc ngân hàng, nhận dạng mã bưu chính, số hóa tài liệu, v.v.'
)

doc.add_paragraph(
    'Tập dữ liệu MNIST (Modified National Institute of Standards and Technology) là một bộ dữ liệu '
    'chuẩn được sử dụng rộng rãi để đánh giá các thuật toán phân loại ảnh. Bộ dữ liệu này chứa '
    '70,000 ảnh chữ số viết tay từ 0 đến 9, với kích thước 28x28 pixels, được chia thành 60,000 '
    'ảnh huấn luyện và 10,000 ảnh kiểm thử.'
)

doc.add_paragraph(
    'Đề tài này tập trung vào việc áp dụng hai phương pháp học máy phổ biến là Multi-Layer '
    'Perceptron (MLP) và Support Vector Machine (SVM) để giải quyết bài toán phân loại chữ số '
    'viết tay trên tập MNIST, đồng thời so sánh hiệu suất của hai phương pháp này.'
)

doc.add_heading('1.2. Mục tiêu nghiên cứu', 2)
doc.add_paragraph(
    'Các mục tiêu cụ thể của đề tài bao gồm:'
)
objectives = [
    'Tìm hiểu và nắm vững kiến thức về mạng nơ-ron MLP và thuật toán SVM.',
    'Xây dựng và huấn luyện mô hình MLP để phân loại chữ số viết tay trên tập MNIST.',
    'Xây dựng và tối ưu hóa mô hình SVM cho cùng bài toán.',
    'Đánh giá và so sánh hiệu suất của hai mô hình dựa trên các độ đo: Accuracy, F1-Score, và thời gian huấn luyện.',
    'Trực quan hóa quá trình huấn luyện và kết quả dự đoán.',
    'Rút ra kết luận về ưu nhược điểm của từng phương pháp.'
]
for obj in objectives:
    doc.add_paragraph(obj, style='List Bullet')

doc.add_heading('1.3. Phạm vi nghiên cứu', 2)
doc.add_paragraph(
    'Phạm vi nghiên cứu của đề tài bao gồm:'
)
scope = [
    'Tập dữ liệu: MNIST dataset (70,000 ảnh chữ số viết tay).',
    'Thuật toán: Multi-Layer Perceptron (MLP) và Support Vector Machine (SVM).',
    'Công cụ: Python với các thư viện scikit-learn, TensorFlow/Keras, matplotlib, numpy.',
    'Môi trường: Jupyter Notebook để thuận tiện cho việc thực nghiệm và trực quan hóa.',
    'Đánh giá: Các độ đo Accuracy, Precision, Recall, F1-Score và thời gian huấn luyện.'
]
for s in scope:
    doc.add_paragraph(s, style='List Bullet')

doc.add_heading('1.4. Ý nghĩa thực tiễn', 2)
doc.add_paragraph(
    'Đề tài mang lại những ý nghĩa thực tiễn sau:'
)
significance = [
    'Cung cấp kiến thức nền tảng về Machine Learning và Deep Learning thông qua bài toán cụ thể.',
    'Rèn luyện kỹ năng lập trình Python và sử dụng các thư viện ML/DL phổ biến.',
    'Hiểu rõ quy trình xây dựng một hệ thống ML từ tiền xử lý dữ liệu, xây dựng mô hình, đến đánh giá kết quả.',
    'Có thể mở rộng ứng dụng cho các bài toán nhận dạng ký tự khác trong thực tế.'
]
for sig in significance:
    doc.add_paragraph(sig, style='List Bullet')

doc.add_page_break()

# ===== CHƯƠNG 2: CƠ SỞ LÝ THUYẾT =====
doc.add_heading('CHƯƠNG 2: CƠ SỞ LÝ THUYẾT', 1)

doc.add_heading('2.1. Tập dữ liệu MNIST', 2)
doc.add_paragraph(
    'MNIST (Modified National Institute of Standards and Technology) là một tập dữ liệu chuẩn '
    'trong lĩnh vực nhận dạng chữ viết tay. Tập dữ liệu này được tạo ra bởi Yann LeCun và cộng sự.'
)

doc.add_paragraph('Đặc điểm của tập MNIST:')
mnist_features = [
    'Tổng số: 70,000 ảnh chữ số viết tay (0-9)',
    'Tập huấn luyện: 60,000 ảnh',
    'Tập kiểm thử: 10,000 ảnh',
    'Kích thước ảnh: 28x28 pixels (grayscale)',
    'Giá trị pixel: 0-255 (0: trắng, 255: đen)',
    'Số lớp: 10 lớp (từ chữ số 0 đến 9)'
]
for feature in mnist_features:
    doc.add_paragraph(feature, style='List Bullet')

doc.add_heading('2.2. Mạng nơ-ron MLP (Multi-Layer Perceptron)', 2)
doc.add_paragraph(
    'Multi-Layer Perceptron (MLP) là một loại mạng nơ-ron nhân tạo thuộc nhóm feedforward neural network, '
    'bao gồm ít nhất ba lớp: lớp đầu vào (input layer), một hoặc nhiều lớp ẩn (hidden layers), và lớp đầu ra '
    '(output layer).'
)

doc.add_paragraph('Cấu trúc MLP:')
mlp_structure = [
    'Input Layer: Nhận dữ liệu đầu vào (ví dụ: 784 neurons cho ảnh 28x28)',
    'Hidden Layers: Các lớp ẩn với số lượng neurons tùy chọn, sử dụng hàm kích hoạt (ReLU, sigmoid, tanh)',
    'Output Layer: Lớp đầu ra với 10 neurons (tương ứng 10 chữ số), sử dụng hàm softmax',
    'Weights và Biases: Được học thông qua quá trình backpropagation',
    'Optimizer: Adam, SGD, RMSprop để tối ưu hóa trọng số',
    'Loss Function: Categorical Cross-Entropy cho bài toán phân loại nhiều lớp'
]
for item in mlp_structure:
    doc.add_paragraph(item, style='List Bullet')

doc.add_paragraph(
    'Quá trình huấn luyện MLP sử dụng thuật toán lan truyền ngược (backpropagation) để cập nhật trọng số '
    'dựa trên gradient descent, nhằm tối thiểu hóa hàm mất mát (loss function).'
)

doc.add_heading('2.3. Máy vector hỗ trợ SVM (Support Vector Machine)', 2)
doc.add_paragraph(
    'Support Vector Machine (SVM) là một thuật toán học máy có giám sát mạnh mẽ, được sử dụng chủ yếu '
    'cho các bài toán phân loại. SVM tìm kiếm một siêu phẳng (hyperplane) tối ưu để phân tách các lớp '
    'dữ liệu với margin lớn nhất.'
)

doc.add_paragraph('Đặc điểm của SVM:')
svm_features = [
    'Mục tiêu: Tìm hyperplane có margin lớn nhất giữa các lớp',
    'Support Vectors: Các điểm dữ liệu gần nhất với hyperplane, quyết định vị trí của đường phân chia',
    'Kernel Trick: Cho phép SVM xử lý dữ liệu phi tuyến bằng cách ánh xạ lên không gian cao hơn',
    'Các loại kernel: Linear, Polynomial, RBF (Radial Basis Function), Sigmoid',
    'Tham số C: Điều chỉnh độ "cứng" của margin (soft margin vs hard margin)',
    'Tham số gamma: Ảnh hưởng đến độ "cong" của đường quyết định (với RBF kernel)'
]
for feature in svm_features:
    doc.add_paragraph(feature, style='List Bullet')

doc.add_paragraph(
    'Đối với bài toán phân loại nhiều lớp như MNIST (10 lớp), SVM sử dụng chiến lược One-vs-Rest (OvR) '
    'hoặc One-vs-One (OvO) để mở rộng từ phân loại nhị phân.'
)

doc.add_heading('2.4. Các độ đo hiệu suất', 2)
doc.add_paragraph(
    'Để đánh giá hiệu suất của các mô hình phân loại, chúng ta sử dụng các độ đo sau:'
)

doc.add_paragraph('Accuracy (Độ chính xác):')
doc.add_paragraph(
    'Tỷ lệ số mẫu được phân loại đúng trên tổng số mẫu.'
)
doc.add_paragraph('Accuracy = (TP + TN) / (TP + TN + FP + FN)')

doc.add_paragraph('Precision (Độ chính xác dương):')
doc.add_paragraph(
    'Tỷ lệ số mẫu dương thực sự trong số các mẫu được dự đoán là dương.'
)
doc.add_paragraph('Precision = TP / (TP + FP)')

doc.add_paragraph('Recall (Độ nhạy):')
doc.add_paragraph(
    'Tỷ lệ số mẫu dương được dự đoán đúng trên tổng số mẫu dương thực sự.'
)
doc.add_paragraph('Recall = TP / (TP + FN)')

doc.add_paragraph('F1-Score:')
doc.add_paragraph(
    'Trung bình điều hòa của Precision và Recall, cân bằng giữa hai độ đo này.'
)
doc.add_paragraph('F1-Score = 2 × (Precision × Recall) / (Precision + Recall)')

doc.add_paragraph('Thời gian huấn luyện:')
doc.add_paragraph(
    'Thời gian cần thiết để huấn luyện mô hình, là một yếu tố quan trọng trong thực tế.'
)

doc.add_page_break()

# ===== CHƯƠNG 3: ỨNG DỤNG VÀ THỰC NGHIỆM =====
doc.add_heading('CHƯƠNG 3: ỨNG DỤNG VÀ THỰC NGHIỆM', 1)

doc.add_heading('3.1. Môi trường thực nghiệm', 2)
doc.add_paragraph('Thông tin về môi trường thực nghiệm:')
environment = [
    'Ngôn ngữ lập trình: Python 3.x',
    'IDE/Notebook: Jupyter Notebook',
    'Thư viện chính:',
    '  - scikit-learn: Xây dựng mô hình SVM và các công cụ ML',
    '  - TensorFlow/Keras: Xây dựng mô hình MLP',
    '  - numpy: Xử lý mảng và tính toán số học',
    '  - matplotlib: Trực quan hóa dữ liệu và kết quả',
    '  - pandas: Xử lý dữ liệu dạng bảng'
]
for env in environment:
    doc.add_paragraph(env, style='List Bullet')

doc.add_heading('3.2. Tiền xử lý dữ liệu', 2)
doc.add_paragraph(
    'Trước khi huấn luyện mô hình, dữ liệu MNIST cần được tiền xử lý:'
)

preprocessing = [
    'Tải dữ liệu: Sử dụng keras.datasets.mnist hoặc sklearn.datasets',
    'Chuẩn hóa: Chia giá trị pixel cho 255 để đưa về khoảng [0, 1]',
    'Reshape: Chuyển ảnh 28x28 thành vector 784 chiều (cho SVM và MLP input)',
    'One-hot encoding: Mã hóa nhãn thành vector 10 chiều (cho MLP output)',
    'Chia tập dữ liệu: Train (60,000), Test (10,000), và có thể tạo validation set'
]
for prep in preprocessing:
    doc.add_paragraph(prep, style='List Bullet')

doc.add_paragraph('Ví dụ code tiền xử lý:')
code = '''from keras.datasets import mnist
import numpy as np

# Load data
(X_train, y_train), (X_test, y_test) = mnist.load_data()

# Normalize
X_train = X_train / 255.0
X_test = X_test / 255.0

# Reshape for MLP/SVM
X_train_flat = X_train.reshape(-1, 784)
X_test_flat = X_test.reshape(-1, 784)'''
doc.add_paragraph(code, style='Intense Quote')

doc.add_heading('3.3. Xây dựng mô hình MLP', 2)
doc.add_paragraph('Quá trình xây dựng và huấn luyện mô hình MLP:')

mlp_steps = [
    'Thiết kế kiến trúc: Input (784) → Hidden layers (512, 256) → Output (10)',
    'Hàm kích hoạt: ReLU cho hidden layers, Softmax cho output layer',
    'Optimizer: Adam với learning rate thích hợp (ví dụ: 0.001)',
    'Loss function: Categorical Cross-Entropy',
    'Batch size: 128 hoặc 256',
    'Epochs: 10-20 epochs với early stopping nếu cần',
    'Regularization: Dropout (0.2-0.5) để tránh overfitting'
]
for step in mlp_steps:
    doc.add_paragraph(step, style='List Bullet')

doc.add_paragraph('Ví dụ code xây dựng MLP:')
mlp_code = '''from keras.models import Sequential
from keras.layers import Dense, Dropout

model = Sequential([
    Dense(512, activation='relu', input_shape=(784,)),
    Dropout(0.2),
    Dense(256, activation='relu'),
    Dropout(0.2),
    Dense(10, activation='softmax')
])

model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])

history = model.fit(X_train_flat, y_train,
                    epochs=10,
                    batch_size=128,
                    validation_split=0.1)'''
doc.add_paragraph(mlp_code, style='Intense Quote')

doc.add_paragraph(
    'Kết quả huấn luyện được trực quan hóa qua đồ thị loss và accuracy theo từng epoch.'
)

doc.add_heading('3.4. Xây dựng mô hình SVM', 2)
doc.add_paragraph('Quá trình xây dựng và tối ưu hóa mô hình SVM:')

svm_steps = [
    'Kernel selection: Thử nghiệm với các kernel (Linear, RBF, Polynomial)',
    'Hyperparameter tuning: Sử dụng GridSearchCV hoặc RandomizedSearchCV',
    'Tham số C: Điều chỉnh trong khoảng [0.1, 1, 10, 100]',
    'Tham số gamma: Điều chỉnh trong khoảng [0.001, 0.01, 0.1, 1] (cho RBF)',
    'Multi-class strategy: One-vs-Rest (OvR) hoặc One-vs-One (OvO)',
    'Scaling: Đảm bảo dữ liệu đã được chuẩn hóa'
]
for step in svm_steps:
    doc.add_paragraph(step, style='List Bullet')

doc.add_paragraph('Ví dụ code xây dựng SVM:')
svm_code = '''from sklearn.svm import SVC
from sklearn.model_selection import GridSearchCV

# Define parameter grid
param_grid = {
    'C': [0.1, 1, 10],
    'gamma': [0.001, 0.01, 0.1],
    'kernel': ['rbf']
}

# Grid search
svm = SVC()
grid_search = GridSearchCV(svm, param_grid, cv=3, verbose=2)
grid_search.fit(X_train_flat, y_train)

# Best model
best_svm = grid_search.best_estimator_
print("Best parameters:", grid_search.best_params_)'''
doc.add_paragraph(svm_code, style='Intense Quote')

doc.add_heading('3.5. So sánh kết quả', 2)
doc.add_paragraph(
    'Sau khi huấn luyện cả hai mô hình, chúng ta tiến hành đánh giá và so sánh hiệu suất:'
)

doc.add_paragraph('Bảng so sánh (mẫu - cần điền kết quả thực tế):')

# Tạo bảng so sánh
table = doc.add_table(rows=5, cols=3)
table.style = 'Light Grid Accent 1'

# Header
header_cells = table.rows[0].cells
header_cells[0].text = 'Độ đo'
header_cells[1].text = 'MLP'
header_cells[2].text = 'SVM'

# Rows
table.rows[1].cells[0].text = 'Accuracy'
table.rows[1].cells[1].text = '[Điền kết quả]'
table.rows[1].cells[2].text = '[Điền kết quả]'

table.rows[2].cells[0].text = 'F1-Score (Macro Average)'
table.rows[2].cells[1].text = '[Điền kết quả]'
table.rows[2].cells[2].text = '[Điền kết quả]'

table.rows[3].cells[0].text = 'Training Time (seconds)'
table.rows[3].cells[1].text = '[Điền kết quả]'
table.rows[3].cells[2].text = '[Điền kết quả]'

table.rows[4].cells[0].text = 'Prediction Time (seconds)'
table.rows[4].cells[1].text = '[Điền kết quả]'
table.rows[4].cells[2].text = '[Điền kết quả]'

doc.add_paragraph()
doc.add_paragraph('Phân tích kết quả:')
analysis = [
    'So sánh độ chính xác (Accuracy): Mô hình nào đạt kết quả cao hơn?',
    'So sánh F1-Score: Đánh giá khả năng cân bằng Precision và Recall',
    'So sánh thời gian: Mô hình nào nhanh hơn trong huấn luyện và dự đoán?',
    'Trade-off: Cân nhắc giữa độ chính xác và thời gian tính toán',
    'Confusion Matrix: Phân tích các lỗi phân loại của từng mô hình',
    'Visualization: Hiển thị các ảnh bị phân loại sai và lý do'
]
for item in analysis:
    doc.add_paragraph(item, style='List Bullet')

doc.add_heading('3.6. Kết luận', 2)
doc.add_paragraph(
    'Qua quá trình thực nghiệm và so sánh, chúng ta có thể rút ra một số kết luận sau:'
)

conclusions = [
    'MLP thường đạt độ chính xác cao hơn nhờ khả năng học các đặc trưng phức tạp',
    'SVM có thể nhanh hơn trong huấn luyện với dữ liệu nhỏ, nhưng chậm với dữ liệu lớn',
    'MLP dễ tùy chỉnh và mở rộng cho các bài toán phức tạp hơn',
    'SVM có nền tảng toán học vững chắc và ít tham số cần điều chỉnh',
    'Cả hai phương pháp đều cho kết quả tốt trên MNIST dataset'
]
for conclusion in conclusions:
    doc.add_paragraph(conclusion, style='List Bullet')

doc.add_paragraph(
    '\n[Thêm phần kết luận chi tiết dựa trên kết quả thực tế của bạn, '
    'bao gồm các con số cụ thể, biểu đồ so sánh, và đánh giá tổng quan.]'
)

doc.add_paragraph()
doc.add_paragraph(
    'Hướng phát triển: Có thể cải thiện kết quả bằng cách sử dụng CNN (Convolutional Neural Network), '
    'ensemble methods, hoặc các kỹ thuật data augmentation.'
)

# Lưu file
doc.save('f:\\hoctap\\LTNC\\BaoCao_MNIST_MLP_SVM.docx')
print("✅ Đã tạo file báo cáo thành công: BaoCao_MNIST_MLP_SVM.docx")
