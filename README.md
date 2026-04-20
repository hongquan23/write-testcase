# Bài Thực Hành: Kiểm Thử Hộp Đen (Black-Box Testing)

## Mô tả
Bài thực hành áp dụng kiểm thử hộp đen cho 8 bài toán lập trình Python, sử dụng các kỹ thuật:
- **Phân lớp tương đương** (Equivalence Partitioning)
- **Phân tích giá trị biên** (Boundary Value Analysis)
- **Dữ liệu hợp lệ và không hợp lệ**

---

## Cấu trúc repo
```
├── solutions.py         # Mã nguồn 8 bài toán
├── test_blackbox.py     # Toàn bộ test cases kiểm thử hộp đen
└── README.md
```

---

## Danh sách bài toán & chiến lược kiểm thử

### Bài 1 & 2: Chu vi / Diện tích hình chữ nhật
| Đầu vào | Đầu ra mong đợi | Lớp tương đương |
|---------|----------------|-----------------|
| dai=5, rong=3 | 16 / 15 | Hợp lệ - bình thường |
| dai=0.001, rong=0.001 | ~0.004 / ~0.00001 | Hợp lệ - biên nhỏ |
| dai=0, rong=5 | Lỗi | Không hợp lệ - biên = 0 |
| dai=-1, rong=3 | Lỗi | Không hợp lệ - âm |
| dai="abc", rong=5 | Lỗi | Không hợp lệ - kiểu sai |

### Bài 3: Giải phương trình bậc 2
| a | b | c | Đầu ra mong đợi | Trường hợp |
|---|---|---|-----------------|------------|
| 1 | -5 | 6 | x1=3, x2=2 | Δ > 0, hai nghiệm |
| 1 | -2 | 1 | x=1 (nghiệm kép) | Δ = 0 |
| 1 | 0 | 1 | Vô nghiệm | Δ < 0 |
| 0 | 2 | 1 | Lỗi | a = 0 (không hợp lệ) |

### Bài 4: Số ngày trong tháng
| Tháng | Năm | Đầu ra | Ghi chú |
|-------|-----|--------|---------|
| 1, 3, 5, 7, 8, 10, 12 | bất kỳ | 31 | Tháng 31 ngày |
| 4, 6, 9, 11 | bất kỳ | 30 | Tháng 30 ngày |
| 2 | 2023 | 28 | Năm thường |
| 2 | 2024 | 29 | Năm nhuận (chia hết 4) |
| 2 | 1900 | 28 | Chia hết 100 nhưng không 400 |
| 2 | 2000 | 29 | Chia hết 400 |
| 0 hoặc 13 | 2023 | Lỗi | Biên ngoài hợp lệ |

### Bài 5: Kiểm tra số nguyên tố
| n | Kết quả | Trường hợp |
|---|---------|------------|
| 2 | True | Biên nhỏ nhất - nguyên tố |
| 97 | True | Số nguyên tố lớn |
| 1 | False | Biên - không phải nguyên tố |
| 0, -7 | False | Không hợp lệ |
| "abc", 3.5 | Lỗi | Kiểu sai |

### Bài 6: Tổng S = 1 - 2 + 3 - ... + n
| n | S | Trường hợp |
|---|---|------------|
| 1 | 1 | Biên nhỏ nhất |
| 2 | -1 | n chẵn |
| 3 | 2 | n lẻ |
| 100 | -50 | n chẵn lớn |
| 0, -1 | Lỗi | Không hợp lệ |

### Bài 7: Tìm UCLN(a, b)
| a | b | UCLN | Trường hợp |
|---|---|------|------------|
| 12 | 8 | 4 | Bình thường |
| 7 | 13 | 1 | Nguyên tố cùng nhau |
| 5 | 5 | 5 | Hai số bằng nhau |
| 1 | 100 | 1 | Biên a=1 |
| 0, -4 | bất kỳ | Lỗi | Không hợp lệ |

### Bài 8: Tổng S = 1! + 2! + ... + n!
| n | S | Trường hợp |
|---|---|------------|
| 1 | 1 | Biên nhỏ nhất |
| 3 | 9 (1+2+6) | Bình thường |
| 4 | 33 (1+2+6+24) | Bình thường |
| 0, -1 | Lỗi | Không hợp lệ |
| "n", 2.5 | Lỗi | Kiểu sai |

---

## Kết quả chạy kiểm thử
```
Ran 85 tests in 0.004s
OK
```
Tất cả **85 test cases** đều PASS ✅

---

## Cách áp dụng kiểm thử hộp đen

### 1. Phân lớp tương đương
Chia miền đầu vào thành các lớp:
- **Lớp hợp lệ**: Số dương, trong khoảng cho phép
- **Lớp không hợp lệ**: Số âm, bằng 0, chuỗi ký tự, None

### 2. Phân tích giá trị biên
Kiểm tra các giá trị tại và xung quanh biên:
- Giá trị nhỏ nhất hợp lệ (vd: n=1, tháng=1)
- Giá trị lớn nhất hợp lệ (vd: tháng=12)
- Giá trị ngay ngoài biên (vd: tháng=0, tháng=13)

### 3. Dữ liệu không hợp lệ
- Kiểu dữ liệu sai (string thay vì số)
- Giá trị đặc biệt (None, float thay vì int)

---

## Issues & Commits

- **Issue 1**: Test cases cho dữ liệu hợp lệ → Commit: `feat: add valid data test cases`
- **Issue 2**: Test cases cho dữ liệu không hợp lệ, biên, ngoại lệ → Commit: `feat: add invalid/boundary/exception test cases`
