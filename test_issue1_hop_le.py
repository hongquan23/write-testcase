import unittest
from solutions import (
    chu_vi_hinh_chu_nhat,
    dien_tich_hinh_chu_nhat,
    giai_phuong_trinh_bac2,
    so_ngay_trong_thang,
    kiem_tra_so_nguyen_to,
    tinh_tong_xen_ke,
    tinh_ucln,
    tinh_giai_thua,
    tinh_tong_giai_thua,
)

# ============================================================
# ISSUE 1: Test cases cho dữ liệu HỢP LỆ
# ============================================================

class TestBai1ChuViHopLe(unittest.TestCase):
    """Bài 1 - Chu vi hình chữ nhật - Dữ liệu hợp lệ"""
    def test_so_nguyen_binh_thuong(self):
        self.assertEqual(chu_vi_hinh_chu_nhat(5, 3), 16)

    def test_so_thuc(self):
        self.assertAlmostEqual(chu_vi_hinh_chu_nhat(2.5, 1.5), 8.0)

    def test_hinh_vuong(self):
        self.assertEqual(chu_vi_hinh_chu_nhat(4, 4), 16)

    def test_gia_tri_bien_min(self):
        self.assertAlmostEqual(chu_vi_hinh_chu_nhat(0.001, 0.001), 0.004)

    def test_gia_tri_bien_lon(self):
        self.assertEqual(chu_vi_hinh_chu_nhat(1000, 500), 3000)


class TestBai2DienTichHopLe(unittest.TestCase):
    """Bài 2 - Diện tích hình chữ nhật - Dữ liệu hợp lệ"""
    def test_so_nguyen(self):
        self.assertEqual(dien_tich_hinh_chu_nhat(5, 3), 15)

    def test_so_thuc(self):
        self.assertAlmostEqual(dien_tich_hinh_chu_nhat(2.5, 4.0), 10.0)

    def test_gia_tri_bien_lon(self):
        self.assertEqual(dien_tich_hinh_chu_nhat(1000, 1000), 1_000_000)

    def test_gia_tri_bien_nho(self):
        self.assertAlmostEqual(dien_tich_hinh_chu_nhat(0.1, 0.1), 0.01)


class TestBai3PhuongTrinhBac2HopLe(unittest.TestCase):
    """Bài 3 - PT bậc 2 - Dữ liệu hợp lệ"""
    def test_hai_nghiem_phan_biet(self):
        # x^2 - 5x + 6 = 0 => x1=3, x2=2
        ket_qua = giai_phuong_trinh_bac2(1, -5, 6)
        self.assertIn("x1=3.0", ket_qua)
        self.assertIn("x2=2.0", ket_qua)

    def test_nghiem_kep(self):
        # x^2 - 2x + 1 = 0 => x=1
        ket_qua = giai_phuong_trinh_bac2(1, -2, 1)
        self.assertIn("Nghiệm kép", ket_qua)
        self.assertIn("x=1.0", ket_qua)

    def test_vo_nghiem(self):
        # x^2 + 1 = 0 => vô nghiệm
        ket_qua = giai_phuong_trinh_bac2(1, 0, 1)
        self.assertIn("vô nghiệm", ket_qua)

    def test_he_so_am(self):
        # -x^2 + x + 2 = 0
        ket_qua = giai_phuong_trinh_bac2(-1, 1, 2)
        self.assertIn("Hai nghiệm", ket_qua)


class TestBai4SoNgayHopLe(unittest.TestCase):
    """Bài 4 - Số ngày trong tháng - Dữ liệu hợp lệ"""
    def test_thang_co_31_ngay(self):
        self.assertEqual(so_ngay_trong_thang(1, 2023), 31)
        self.assertEqual(so_ngay_trong_thang(7, 2023), 31)
        self.assertEqual(so_ngay_trong_thang(12, 2023), 31)

    def test_thang_co_30_ngay(self):
        self.assertEqual(so_ngay_trong_thang(4, 2023), 30)
        self.assertEqual(so_ngay_trong_thang(6, 2023), 30)

    def test_thang_2_nam_thuong(self):
        self.assertEqual(so_ngay_trong_thang(2, 2023), 28)

    def test_thang_2_nam_nhuan_chia_het_4(self):
        self.assertEqual(so_ngay_trong_thang(2, 2024), 29)

    def test_thang_2_nam_nhuan_chia_het_400(self):
        self.assertEqual(so_ngay_trong_thang(2, 2000), 29)

    def test_thang_2_khong_nhuan_chia_het_100(self):
        self.assertEqual(so_ngay_trong_thang(2, 1900), 28)

    def test_gia_tri_bien_thang_1(self):
        self.assertEqual(so_ngay_trong_thang(1, 2023), 31)

    def test_gia_tri_bien_thang_12(self):
        self.assertEqual(so_ngay_trong_thang(12, 2023), 31)


class TestBai5SoNguyenToHopLe(unittest.TestCase):
    """Bài 5 - Kiểm tra số nguyên tố - Dữ liệu hợp lệ"""
    def test_so_2_la_nguyen_to(self):
        self.assertTrue(kiem_tra_so_nguyen_to(2))

    def test_so_3_la_nguyen_to(self):
        self.assertTrue(kiem_tra_so_nguyen_to(3))

    def test_so_13_la_nguyen_to(self):
        self.assertTrue(kiem_tra_so_nguyen_to(13))

    def test_so_97_la_nguyen_to(self):
        self.assertTrue(kiem_tra_so_nguyen_to(97))

    def test_so_4_khong_phai_nguyen_to(self):
        self.assertFalse(kiem_tra_so_nguyen_to(4))

    def test_so_1_khong_phai_nguyen_to(self):
        self.assertFalse(kiem_tra_so_nguyen_to(1))

    def test_so_0_khong_phai_nguyen_to(self):
        self.assertFalse(kiem_tra_so_nguyen_to(0))


class TestBai6TongXenKeHopLe(unittest.TestCase):
    """Bài 6 - Tổng xen kẽ - Dữ liệu hợp lệ"""
    def test_n_bang_1(self):
        self.assertEqual(tinh_tong_xen_ke(1), 1)

    def test_n_bang_2(self):
        self.assertEqual(tinh_tong_xen_ke(2), -1)   # 1-2

    def test_n_bang_3(self):
        self.assertEqual(tinh_tong_xen_ke(3), 2)    # 1-2+3

    def test_n_bang_4(self):
        self.assertEqual(tinh_tong_xen_ke(4), -2)   # 1-2+3-4

    def test_n_bang_100(self):
        self.assertEqual(tinh_tong_xen_ke(100), -50)

    def test_gia_tri_bien_n_lon(self):
        self.assertEqual(tinh_tong_xen_ke(1000), -500)


class TestBai7UCLNHopLe(unittest.TestCase):
    """Bài 7 - UCLN - Dữ liệu hợp lệ"""
    def test_ucln_co_ban(self):
        self.assertEqual(tinh_ucln(12, 8), 4)

    def test_ucln_nguyen_to_cung_nhau(self):
        self.assertEqual(tinh_ucln(7, 13), 1)

    def test_ucln_bang_so_nho_hon(self):
        self.assertEqual(tinh_ucln(12, 4), 4)

    def test_ucln_hai_so_bang_nhau(self):
        self.assertEqual(tinh_ucln(5, 5), 5)

    def test_gia_tri_bien_1(self):
        self.assertEqual(tinh_ucln(1, 100), 1)

    def test_ucln_lon(self):
        self.assertEqual(tinh_ucln(100, 75), 25)


class TestBai8TongGiaiThuaHopLe(unittest.TestCase):
    """Bài 8 - Tổng giai thừa - Dữ liệu hợp lệ"""
    def test_giai_thua_0(self):
        self.assertEqual(tinh_giai_thua(0), 1)

    def test_giai_thua_1(self):
        self.assertEqual(tinh_giai_thua(1), 1)

    def test_giai_thua_5(self):
        self.assertEqual(tinh_giai_thua(5), 120)

    def test_tong_n_bang_1(self):
        self.assertEqual(tinh_tong_giai_thua(1), 1)    # 1! = 1

    def test_tong_n_bang_3(self):
        self.assertEqual(tinh_tong_giai_thua(3), 9)    # 1+2+6 = 9

    def test_tong_n_bang_4(self):
        self.assertEqual(tinh_tong_giai_thua(4), 33)   # 1+2+6+24 = 33

    def test_gia_tri_bien_n_bang_1(self):
        self.assertEqual(tinh_tong_giai_thua(1), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
