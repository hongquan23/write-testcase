import unittest
from solutions import (
    chu_vi_hinh_chu_nhat,
    dien_tich_hinh_chu_nhat,
    giai_phuong_trinh_bac2,
    so_ngay_trong_thang,
    kiem_tra_so_nguyen_to,
    tinh_tong_xen_ke,
    tinh_ucln,
    tinh_tong_giai_thua,
)

# ============================================================
# ISSUE 2: Test cases cho dữ liệu KHÔNG HỢP LỆ / BIÊN / NGOẠI LỆ
# ============================================================

class TestBai1ChuViKhongHopLe(unittest.TestCase):
    """Bài 1 - Chu vi - Không hợp lệ / Biên / Ngoại lệ"""
    def test_dai_bang_0(self):
        # Biên: đúng bằng 0 -> không hợp lệ
        self.assertIn("Lỗi", str(chu_vi_hinh_chu_nhat(0, 5)))

    def test_rong_am(self):
        self.assertIn("Lỗi", str(chu_vi_hinh_chu_nhat(5, -3)))

    def test_ca_hai_am(self):
        self.assertIn("Lỗi", str(chu_vi_hinh_chu_nhat(-1, -2)))

    def test_chuoi_ky_tu(self):
        # Ngoại lệ: kiểu sai
        self.assertIn("Lỗi", str(chu_vi_hinh_chu_nhat("abc", 5)))

    def test_none(self):
        # Ngoại lệ: None
        self.assertIn("Lỗi", str(chu_vi_hinh_chu_nhat(None, 5)))

    def test_ca_hai_bang_0(self):
        # Biên: cả hai đều = 0
        self.assertIn("Lỗi", str(chu_vi_hinh_chu_nhat(0, 0)))


class TestBai2DienTichKhongHopLe(unittest.TestCase):
    """Bài 2 - Diện tích - Không hợp lệ / Biên / Ngoại lệ"""
    def test_dai_am(self):
        self.assertIn("Lỗi", str(dien_tich_hinh_chu_nhat(-5, 3)))

    def test_rong_bang_0(self):
        # Biên: rộng = 0
        self.assertIn("Lỗi", str(dien_tich_hinh_chu_nhat(5, 0)))

    def test_chuoi(self):
        # Ngoại lệ: kiểu sai
        self.assertIn("Lỗi", str(dien_tich_hinh_chu_nhat("10", 5)))

    def test_ca_hai_am(self):
        self.assertIn("Lỗi", str(dien_tich_hinh_chu_nhat(-3, -4)))

    def test_none(self):
        self.assertIn("Lỗi", str(dien_tich_hinh_chu_nhat(None, 5)))


class TestBai3PhuongTrinhKhongHopLe(unittest.TestCase):
    """Bài 3 - PT bậc 2 - Không hợp lệ / Biên / Ngoại lệ"""
    def test_a_bang_0(self):
        # Biên đặc biệt: a=0 không phải PT bậc 2
        self.assertIn("Lỗi", str(giai_phuong_trinh_bac2(0, 2, 1)))

    def test_he_so_la_chuoi(self):
        # Ngoại lệ: kiểu sai
        self.assertIn("Lỗi", str(giai_phuong_trinh_bac2("a", 2, 1)))

    def test_delta_am_vo_nghiem(self):
        # Trường hợp biên: delta < 0 -> vô nghiệm thực
        ket_qua = giai_phuong_trinh_bac2(1, 0, 5)
        self.assertIn("vô nghiệm", str(ket_qua))

    def test_none_he_so(self):
        self.assertIn("Lỗi", str(giai_phuong_trinh_bac2(None, 1, 1)))


class TestBai4SoNgayKhongHopLe(unittest.TestCase):
    """Bài 4 - Số ngày - Không hợp lệ / Biên / Ngoại lệ"""
    def test_thang_0(self):
        # Biên dưới: tháng = 0 (ngay dưới biên hợp lệ)
        self.assertIn("Lỗi", str(so_ngay_trong_thang(0, 2023)))

    def test_thang_13(self):
        # Biên trên: tháng = 13 (ngay trên biên hợp lệ)
        self.assertIn("Lỗi", str(so_ngay_trong_thang(13, 2023)))

    def test_nam_am(self):
        self.assertIn("Lỗi", str(so_ngay_trong_thang(5, -1)))

    def test_nam_bang_0(self):
        # Biên: năm = 0
        self.assertIn("Lỗi", str(so_ngay_trong_thang(5, 0)))

    def test_thang_la_chuoi(self):
        # Ngoại lệ: kiểu sai
        self.assertIn("Lỗi", str(so_ngay_trong_thang("abc", 2023)))

    def test_thang_am(self):
        self.assertIn("Lỗi", str(so_ngay_trong_thang(-1, 2023)))


class TestBai5SoNguyenToKhongHopLe(unittest.TestCase):
    """Bài 5 - Số nguyên tố - Không hợp lệ / Biên / Ngoại lệ"""
    def test_so_am(self):
        # Không hợp lệ: số âm
        self.assertFalse(kiem_tra_so_nguyen_to(-7))

    def test_n_la_chuoi(self):
        # Ngoại lệ: kiểu sai
        self.assertIn("Lỗi", str(kiem_tra_so_nguyen_to("abc")))

    def test_n_la_float(self):
        # Ngoại lệ: float không phải int
        self.assertIn("Lỗi", str(kiem_tra_so_nguyen_to(3.5)))

    def test_gia_tri_bien_n_bang_1(self):
        # Biên: 1 không phải số nguyên tố
        self.assertFalse(kiem_tra_so_nguyen_to(1))

    def test_gia_tri_bien_n_bang_0(self):
        # Biên: 0
        self.assertFalse(kiem_tra_so_nguyen_to(0))

    def test_none(self):
        self.assertIn("Lỗi", str(kiem_tra_so_nguyen_to(None)))


class TestBai6TongXenKeKhongHopLe(unittest.TestCase):
    """Bài 6 - Tổng xen kẽ - Không hợp lệ / Biên / Ngoại lệ"""
    def test_n_bang_0(self):
        # Biên: 0 < 1 -> không hợp lệ
        self.assertIn("Lỗi", str(tinh_tong_xen_ke(0)))

    def test_n_am(self):
        self.assertIn("Lỗi", str(tinh_tong_xen_ke(-5)))

    def test_n_la_float(self):
        # Ngoại lệ: float
        self.assertIn("Lỗi", str(tinh_tong_xen_ke(3.5)))

    def test_n_la_chuoi(self):
        # Ngoại lệ: kiểu sai
        self.assertIn("Lỗi", str(tinh_tong_xen_ke("n")))

    def test_none(self):
        self.assertIn("Lỗi", str(tinh_tong_xen_ke(None)))


class TestBai7UCLNKhongHopLe(unittest.TestCase):
    """Bài 7 - UCLN - Không hợp lệ / Biên / Ngoại lệ"""
    def test_a_bang_0(self):
        # Biên: a = 0
        self.assertIn("Lỗi", str(tinh_ucln(0, 5)))

    def test_b_am(self):
        self.assertIn("Lỗi", str(tinh_ucln(5, -3)))

    def test_ca_hai_am(self):
        self.assertIn("Lỗi", str(tinh_ucln(-4, -8)))

    def test_la_chuoi(self):
        # Ngoại lệ: kiểu sai
        self.assertIn("Lỗi", str(tinh_ucln("a", 5)))

    def test_ca_hai_bang_0(self):
        # Biên: cả hai = 0
        self.assertIn("Lỗi", str(tinh_ucln(0, 0)))

    def test_none(self):
        self.assertIn("Lỗi", str(tinh_ucln(None, 5)))


class TestBai8TongGiaiThuaKhongHopLe(unittest.TestCase):
    """Bài 8 - Tổng giai thừa - Không hợp lệ / Biên / Ngoại lệ"""
    def test_n_bang_0(self):
        # Biên: 0 < 1 -> không hợp lệ
        self.assertIn("Lỗi", str(tinh_tong_giai_thua(0)))

    def test_n_am(self):
        self.assertIn("Lỗi", str(tinh_tong_giai_thua(-3)))

    def test_n_la_float(self):
        # Ngoại lệ: float
        self.assertIn("Lỗi", str(tinh_tong_giai_thua(2.5)))

    def test_n_la_chuoi(self):
        # Ngoại lệ: kiểu sai
        self.assertIn("Lỗi", str(tinh_tong_giai_thua("n")))

    def test_none(self):
        self.assertIn("Lỗi", str(tinh_tong_giai_thua(None)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
