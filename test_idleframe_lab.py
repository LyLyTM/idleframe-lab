import unittest
from fractions import Fraction as F

import idleframe_lab as lab


class TestIdleFrame(unittest.TestCase):
    def test_stack_cut_ratio(self):
        self.assertEqual(lab.cut_ratio(lab.STACK_CUT, lab.STACK_CUT_BASE), F(35, 4))  # 8,75x

    def test_pour_cut_ratio(self):
        r = lab.cut_ratio(lab.POUR_CUT, lab.POUR_CUT_BASE)
        self.assertEqual(r, F(290, 31))
        self.assertAlmostEqual(float(r), 9.3548, places=4)

    def test_excess_pp(self):
        self.assertEqual(lab.excess_pp(lab.STACK_CUT, lab.STACK_CUT_BASE), F(434, 10))
        self.assertEqual(lab.excess_pp(lab.POUR_CUT, lab.POUR_CUT_BASE), F(259, 10))

    def test_attributable_share(self):
        self.assertAlmostEqual(
            float(lab.attributable_share(lab.STACK_CUT, lab.STACK_CUT_BASE)) * 100,
            88.5714, places=4)
        self.assertAlmostEqual(
            float(lab.attributable_share(lab.POUR_CUT, lab.POUR_CUT_BASE)) * 100,
            89.3103, places=4)

    def test_replay_miss_ratios(self):
        self.assertEqual(lab.miss_ratio(*lab.REPLAY_POUR_CLOSE), F(55, 3))   # 18,33x
        self.assertEqual(lab.miss_ratio(*lab.REPLAY_STACK_RELEASE), F(47, 5))  # 9,4x

    def test_replay_relative_hit(self):
        self.assertAlmostEqual(float(lab.relative_hit(*lab.REPLAY_POUR_CLOSE)) * 100,
                               46.3918, places=4)
        self.assertAlmostEqual(float(lab.relative_hit(*lab.REPLAY_STACK_RELEASE)) * 100,
                               55.7895, places=4)

    def test_fisher_pilot(self):
        p_pour = lab.fisher_one_sided(0, 5, 5, 10)
        p_stack = lab.fisher_one_sided(1, 5, 4, 5)
        self.assertEqual(p_pour, F(12, 143))
        self.assertEqual(p_stack, F(13, 126))
        # Cả hai đều trên 0,05 một phía: pilot chưa đủ lực thống kê
        self.assertGreater(float(p_pour), 0.05)
        self.assertGreater(float(p_stack), 0.05)

    def test_zero_of_five_upper_bound(self):
        self.assertAlmostEqual(lab.zero_success_upper95(5), 0.4507, places=4)

    def test_pause_kept(self):
        self.assertEqual([lab.pause_kept(r) for r in lab.PAUSE_REMOVED],
                         [F(24, 100), F(10, 100)])

    def test_protected_window_doubles(self):
        self.assertEqual(lab.protected_window_ratio(), F(2, 1))
        self.assertEqual(lab.PROTECT_BEFORE_S, 0)

    def test_toy_and_denominators(self):
        # Bảo vệ phía sau bao nhiêu cũng không giữ được ngữ cảnh phía trước
        for protect in (0, 10, 100, 1000):
            self.assertEqual(lab.toy_pause_cut(30, protect), 0)
        # Mẫu số không in: 49% có thể là 17/35, 5,6% có thể là 1/18
        self.assertEqual(lab.rounding_denominators("5.6"), (18, 1))
        n, k = lab.rounding_denominators("49")
        self.assertLessEqual(n, 51)


if __name__ == "__main__":
    unittest.main()
