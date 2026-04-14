# Hệ thống AI phát hiện Phishing

Hệ thống AI phát hiện Phishing đa kênh bao gồm URL, Email (.eml), PDF, Ảnh/QR. Mô hình sử dụng kết hợp Random Forest, CNN (EfficientNetB0) và được triển khai bằng Web Appplication kết hợp Chrome Extension để kiểm tra nhanh các nguy cơ phishing.

## Tổng quan

Dự án tập trung vào việc ứng dụng trí tuệ nhân tạo để phát hiện và ngăn chặn các cuộc tấn công phishing qua các định dạng dữ liệu phổ biến như URL, Email, PDF, hình ảnh và mã QR. Hệ thống sử dụng thuật toán Random Forest để phân loại dữ liệu văn bản và mạng nơ-ron tích chập (CNN) dựa trên EfficientNetB0 để xử lý hình ảnh. 

Nghiên cứu dựa trên dữ liệu từ các nguồn uy tín như PhishTank, OpenPhish, Kaggle, Majestic Million, CIRCL Images Phishing Dataset, CIC-Evasive-PDFMal2022, Nazario Phishing Corpus và SpamAssassin Public Corpus. Hệ thống được triển khai dưới dạng ứng dụng Web để kiểm tra file/upload và Chrome Extension để kiểm tra nhanh URL trên trình duyệt.

Mục tiêu chính là xây dựng một giải pháp bảo mật thực tiễn, dễ sử dụng, hiệu suất cao và có khả năng tích hợp vào các hệ thống an ninh mạng, giúp bảo vệ người dùng trước các mối đe dọa Phishing ngày càng tinh vi.

## Chức năng

- **Kiểm tra URL**: Trích xuất khoảng 19 đặc trưng (độ dài URL, số ký tự đặc biệt, số subdomain, IP, ký tự Unicode, ...) và phân loại bằng Random Forest.
- **Kiểm tra Email (.eml)**: Trích xuất header & metadata (from, received, x-spam-*, span_time, mismatch domain, ...) và phân loại bằng Random Forest.
- **Kiểm tra File PDF**: Phân tích đặc trưng kỹ thuật (kích thước file, số trang, script, metadata, ...) và phân loại bằng Random Forest.
- **Kiểm tra Ảnh / QR**: Phát hiện và giải mã QR bằng pyzbar (trích xuất URL nếu có), hoặc sử dụng EfficientNetB0 để trích xuất đặc trưng hình ảnh và phân loại (phát hiện giao diện web giả mạo, logo mờ, font chữ bất thường).
- **Giao diện Web**: Hỗ trợ upload file (email, PDF, ảnh), kiểm tra URL, preview nội dung, và hiển thị kết quả (khả năng phishing % và kết luận).
- **Chrome Extension**: Kiểm tra nhanh URL đang truy cập bằng cách gửi request đến API web app.
- **Tích hợp thực tế**: Hệ thống xử lý dữ liệu thời gian thực, dễ triển khai trên web server và trình duyệt.

## Cài đặt

### Yêu cầu hệ thống
- Python 3.12+
- NodeJS
- Môi trường: PyCharm hoặc Visual Studio Code, khuyến nghị GPU cho CNN.

### Hướng dẫn cài đặt
1. Clone repository
```
git clone https://github.com/endervos/PhishingAI.git
```
2. Cài đặt Backend
- Cài đặt các thư viện như RandomForest, TensorFlow, Keras, pyzbar, urlparse, ...
```
cd .\backend\
python app.py
```

3. Cài đặt frontend
```
cd .\frontend\
npm install
npm start
```

## Hiệu năng mô hình

Hệ thống sử dụng:
- **Random Forest**: Cho URL, Email, PDF. Sử dụng Gini Impurity để chọn đặc trưng quan trọng, chống overfitting qua ensemble learning.
- **CNN (EfficientNetB0)**: Transfer learning từ ImageNet cho trích xuất đặc trưng hình ảnh.

Kết quả thực nghiệm (dựa trên tập kiểm tra):
| Loại dữ liệu | Mô hình             | Accuracy                  | Precision | Recall |
| ------------ | ------------------- | ------------------------- | --------- | ------ |
| URL          | Random Forest       | 0.93                      | 0.95      | 0.95   |
| PDF          | Random Forest       | 0.99                      | 0.99      | 0.99   |
| Email        | Random Forest       | 0.99                      | 1.00      | 0.99   |
| Image / QR   | EfficientNetB0      | 0.88                      | —         | —      |


Đánh giá trên dữ liệu thực tế cho thấy hệ thống hiệu quả trong việc giảm false positive và phát hiện các trường hợp tinh vi (URL rút gọn, mã QR độc hại, giao diện giả mạo).

## Nguồn dữ liệu

- **URL**: PhishTank, OpenPhish, UCI Phishing URL Dataset, Majestic Million.
- **Ảnh**: CIRCL Images Phishing Dataset.
- **PDF**: CIC-Evasive-PDFMal2022.
- **Email**: Nazario Phishing Corpus, SpamAssassin Public Corpus.

## Hạn chế

- Random Forest: Thời gian inference chậm với rừng cây lớn, khó giải thích quyết định.
- CNN: Yêu cầu tài nguyên cao, dễ overfitting nếu dữ liệu hạn chế.
- Hạn chế chung: Dữ liệu thiên lệch hoặc chất lượng kém có thể ảnh hưởng hiệu suất.

## Hướng phát triển

- Mở rộng sang Smishing/Vishing.
- Tích hợp BERT/LSTM cho phân tích nội dung sâu.
- Sử dụng Explainable AI (SHAP/LIME) để minh bạch.
- Adversarial Training để chống tấn công giả mạo mô hình.

## Tài liệu tham khảo

- IBM Security, Cost of a Data Breach Report, 2022. [https://www.ibm.com/security/data-breach](https://www.ibm.com/security/data-breach)
- ENISA, Threat Landscape Report, 2021. [https://www.enisa.europa.eu/publications/enisa-threat-landscape-2021](https://www.enisa.europa.eu/publications/enisa-threat-landscape-2021)
- Breiman, L. (2001). Random Forests. Machine Learning, 45(1), 5-32.
- Yann Lecun et al. (2015). Deep Learning. Nature, 521(7553), 436-444.
- Các nguồn dữ liệu: PhishTank, OpenPhish, UCI ML Repository, CIRCL, CIC, Nazario Corpus, SpamAssassin.