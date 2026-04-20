import math

# ============================================================
# Bài 1: Tính chu vi hình chữ nhật
# ============================================================
def chu_vi_hinh_chu_nhat(dai, rong):
    """
    Đầu vào: dai (float/int), rong (float/int) - chiều dài và chiều rộng
    Đầu ra: chu vi (float) hoặc thông báo lỗi (str)
    """
    if not isinstance(dai, (int, float)) or not isinstance(rong, (int, float)):
        return "Lỗi: Đầu vào phải là số"
    if dai <= 0 or rong <= 0:
        return "Lỗi: Chiều dài và chiều rộng phải > 0"
    return 2 * (dai + rong)


# ============================================================
# Bài 2: Tính diện tích hình chữ nhật
# ============================================================
def dien_tich_hinh_chu_nhat(dai, rong):
    """
    Đầu vào: dai (float/int), rong (float/int)
    Đầu ra: diện tích (float) hoặc thông báo lỗi (str)
    """
    if not isinstance(dai, (int, float)) or not isinstance(rong, (int, float)):
        return "Lỗi: Đầu vào phải là số"
    if dai <= 0 or rong <= 0:
        return "Lỗi: Chiều dài và chiều rộng phải > 0"
    return dai * rong


# ============================================================
# Bài 3: Giải phương trình bậc 2: ax² + bx + c = 0
# ============================================================
def giai_phuong_trinh_bac2(a, b, c):
    """
    Đầu vào: a, b, c (float/int) - hệ số phương trình
    Đầu ra: kết quả dạng string mô tả nghiệm
    """
    if not all(isinstance(x, (int, float)) for x in [a, b, c]):
        return "Lỗi: Hệ số phải là số"
    if a == 0:
        return "Lỗi: a ≠ 0 (không phải phương trình bậc 2)"
    delta = b**2 - 4*a*c
    if delta > 0:
        x1 = (-b + math.sqrt(delta)) / (2*a)
        x2 = (-b - math.sqrt(delta)) / (2*a)
        return f"Hai nghiệm phân biệt: x1={round(x1,4)}, x2={round(x2,4)}"
    elif delta == 0:
        x = -b / (2*a)
        return f"Nghiệm kép: x={round(x,4)}"
    else:
        return "Phương trình vô nghiệm thực"


# ============================================================
# Bài 4: Tính số ngày của một tháng
# ============================================================
def so_ngay_trong_thang(thang, nam):
    """
    Đầu vào: thang (int) 1-12, nam (int) > 0
    Đầu ra: số ngày (int) hoặc thông báo lỗi (str)
    """
    if not isinstance(thang, int) or not isinstance(nam, int):
        return "Lỗi: Tháng và năm phải là số nguyên"
    if thang < 1 or thang > 12:
        return "Lỗi: Tháng phải từ 1 đến 12"
    if nam <= 0:
        return "Lỗi: Năm phải > 0"
    
    def is_leap(y):
        return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)
    
    days_in_month = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if thang == 2 and is_leap(nam):
        return 29
    return days_in_month[thang]


# ============================================================
# Bài 5: Kiểm tra số nguyên tố
# ============================================================
def kiem_tra_so_nguyen_to(n):
    """
    Đầu vào: n (int)
    Đầu ra: True/False hoặc thông báo lỗi (str)
    """
    if not isinstance(n, int):
        return "Lỗi: n phải là số nguyên"
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


# ============================================================
# Bài 6: Tính tổng S = 1 - 2 + 3 - 4 + ... + n
# ============================================================
def tinh_tong_xen_ke(n):
    """
    Đầu vào: n (int) >= 1
    Đầu ra: tổng S (int) hoặc thông báo lỗi (str)
    """
    if not isinstance(n, int):
        return "Lỗi: n phải là số nguyên"
    if n < 1:
        return "Lỗi: n phải >= 1"
    S = 0
    for i in range(1, n + 1):
        if i % 2 == 1:
            S += i
        else:
            S -= i
    return S


# ============================================================
# Bài 7: Tìm UCLN (GCD) của a và b
# ============================================================
def tinh_ucln(a, b):
    """
    Đầu vào: a, b (int) > 0
    Đầu ra: UCLN (int) hoặc thông báo lỗi (str)
    """
    if not isinstance(a, int) or not isinstance(b, int):
        return "Lỗi: a và b phải là số nguyên"
    if a <= 0 or b <= 0:
        return "Lỗi: a và b phải > 0"
    while b != 0:
        a, b = b, a % b
    return a


# ============================================================
# Bài 8: Tính S = 1! + 2! + 3! + ... + n!
# ============================================================
def tinh_giai_thua(n):
    """Hàm tính giai thừa của n"""
    if n == 0 or n == 1:
        return 1
    return n * tinh_giai_thua(n - 1)

def tinh_tong_giai_thua(n):
    """
    Đầu vào: n (int) >= 1
    Đầu ra: tổng S (int) hoặc thông báo lỗi (str)
    """
    if not isinstance(n, int):
        return "Lỗi: n phải là số nguyên"
    if n < 1:
        return "Lỗi: n phải >= 1"
    return sum(tinh_giai_thua(i) for i in range(1, n + 1))
