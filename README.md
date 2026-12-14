# mordell — S-box động từ đường cong Mordell & mã hóa ảnh

Sinh S-box động từ đường cong Mordell trên GF(2⁸), dùng S-box đó trong AES-256 để
mã hóa ảnh (CBC/ECB). Người dùng nhập **hai khóa độc lập**: khóa AES-256 và khóa sinh S-box.
Kèm theo bộ đánh giá chất lượng S-box và ảnh mã hóa. Có cả CLI và
giao diện PyQt6.

## Cài đặt

Yêu cầu Python ≥ 3.9 (numpy, pillow, pyqt6, matplotlib):

```
pip install -r requirements.txt
```

## Lệnh chính

| Việc | Lệnh |
|---|---|
| Kiểm thử (52 test) | `python main.py selftest` |
| Mã hóa ảnh | `python main.py encrypt data/images/lena.png lena_enc.png --key "khoa-aes" --sbox-key "khoa-sbox"` |
| Giải mã ảnh | `python main.py decrypt lena_enc.png lena_dec.png --key "khoa-aes" --sbox-key "khoa-sbox"` |
| In bảng S-box từ khóa S-box | `python main.py sbox --sbox-key "khoa-sbox"` |
| S-box theo đa thức | `python main.py sbox --poly 283` |
| Đánh giá một S-box | `python main.py eval-sbox --sbox-key "khoa-sbox"` |
| So sánh với 3 S-box tham chiếu | `python main.py compare` |
| Đánh giá một ảnh | `python main.py eval-image data/images/lena.png` |
| Thực nghiệm chương 3 | `python -m experiments.chapter3` |
| Thử xác thực và dẫn xuất khóa | `python -m experiments.chapter3_security` |
| Mở giao diện | `python ui.py` |

Tệp `.meta` chứa IV, chế độ, kích thước gốc, muối và HMAC. Mỗi mật khẩu (AES, S-box) được dẫn xuất
riêng bằng PBKDF2-HMAC-SHA256; khóa HMAC dẫn xuất từ cả hai, nên sai một trong hai khóa hoặc dữ liệu
bị sửa thì giải mã bị từ chối. Tệp mã hóa bằng
phiên bản cũ (không có HMAC hoặc một khóa) không giải mã được nữa. ECB không dùng IV và làm lộ cấu trúc
ảnh nên chỉ dùng để minh họa.

## Giao diện

6 tab: **Trang chủ** · **Mã hóa & Giải mã ảnh** · **Đánh giá S-box** ·
**So sánh S-box** · **Đánh giá ảnh mã hóa** · **Tấn công ảnh**.

- Mã hóa/giải mã với CBC hoặc ECB, xem trước ảnh, tự đối chiếu ảnh gốc sau khi giải mã.
- Đánh giá S-box: bảng 16×16 (hex/thập phân), sao chép TSV; so sánh 4 S-box kèm biểu đồ.
- Đánh giá ảnh: entropy, tương quan (ngang/dọc/chéo), GLCM, NPCR/UACI (chọn vị trí đổi 1 bit: đầu, giữa, cuối ảnh), histogram,
  ECB vs CBC, độ nhạy.
- Tấn công ảnh: cắt 1/16, 1/4 bản mã, nhiễu muối tiêu, sửa 1 bit, khóa sai, ảnh toàn đen/trắng;
  so sánh lớp mã hóa ảnh (PSNR) với lớp tệp (HMAC từ chối).
- Tác vụ nặng chạy nền (QThread) với thanh tiến trình và nút Huỷ.
- Xuất báo cáo TXT/CSV/JSON, nút Mở thư mục; giao diện mở maximized.
- Phím tắt: `F11` toàn màn hình, `Esc` thu nhỏ, `F1` danh sách phím tắt, `Ctrl+H` Trang chủ.
- Logo/banner tab Trang chủ: đặt `gui/assets/logo_truong.png` và `gui/assets/banner.png`;
  thông tin đề tài sửa trong `gui/tabs/home_tab.py`.

## Cấu trúc

```
main.py             CLI
ui.py               điểm vào GUI
gui/                giao diện PyQt6 (tabs, widgets, theme, export, workers)
core/               GF(2ⁿ), Mordell, S-box (n = 8), AES-256, CBC/ECB, mã hóa ảnh
metrics/            NL, SAC, BIC, LAP, DAP; entropy, NPCR, UACI, PSNR...
reference/          3 S-box tham chiếu (AES, Weierstrass, hỗn loạn), số liệu in trong [1]
experiments/        ví dụ chương 2, thực nghiệm chương 3
tests/              kiểm thử tự động (unittest)
data/images/        ảnh thử chuẩn (lena, baboon, peppers, airplane, boat, clock: USC-SIPI)
```

## Kết quả & kiểm thử

- `python -m experiments.chapter3` sinh số liệu JSON và 6 hình vào `results/chapter3/`
  (thư mục này nằm trong `.gitignore`).
- `python main.py selftest` hoặc `python -m unittest discover -s tests`: 52 test.
