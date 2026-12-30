"""Kiểm chứng số học chính xác (Fraction) abstract arXiv:2612.46019.

Idle-Frame Removal Can Erase Gripper Events (Xinlei Li, Jing Du, Xian Li,
nộp 29/12/2026). Chỉ dùng con số trong abstract chính thức; không chạy
mô hình gốc. Thư viện chuẩn thuần.
"""
from fractions import Fraction as F
from math import comb

# --- Số liệu abstract ---
STACK_CUT = F(49, 100)        # sự kiện gripper stacking gần điểm cắt/bị loại
STACK_CUT_BASE = F(56, 1000)  # 5,6% khi xuất lại không loại pause
POUR_CUT = F(29, 100)
POUR_CUT_BASE = F(31, 1000)   # 3,1%
REPLAY_POUR_CLOSE = (F(45, 100), F(97, 100))    # trimmed vs re-exported
REPLAY_STACK_RELEASE = (F(53, 100), F(95, 100))
PILOT_POUR = ((0, 5), (5, 10))    # (thành công, tổng) trimmed, re-exported
PILOT_STACK = ((1, 5), (4, 5))
PAUSE_REMOVED = (F(76, 100), F(90, 100))  # cửa sổ bảo vệ 1s hai phía
PROTECT_AFTER_S = 1   # exporter gốc chỉ bảo vệ 1s SAU sự kiện
PROTECT_BEFORE_S = 0
HOLD_S = 46           # giữ khối >=46s, không in timeout/mẫu số


def cut_ratio(trimmed, base):
    """Tỉ lệ sự kiện bị ảnh hưởng gấp bao nhiêu lần nền không loại pause."""
    return trimmed / base


def excess_pp(trimmed, base):
    """Phần trăm điểm vượt nền (điểm phần trăm)."""
    return (trimmed - base) * 100


def attributable_share(trimmed, base):
    """Tỉ trọng phần bị ảnh hưởng quy được cho việc loại pause."""
    return (trimmed - base) / trimmed


def miss_ratio(trimmed_hit, base_hit):
    """Tỉ lệ bỏ sót sự kiện trong replay: trimmed gấp mấy lần re-exported."""
    return (1 - trimmed_hit) / (1 - base_hit)


def relative_hit(trimmed_hit, base_hit):
    return trimmed_hit / base_hit


def fisher_one_sided(a_success, a_total, b_success, b_total):
    """P(nhóm A thành công <= quan sát) khi tổng thành công cố định."""
    total_success = a_success + b_success
    n = a_total + b_total
    num = sum(
        comb(total_success, k) * comb(n - total_success, a_total - k)
        for k in range(0, a_success + 1)
        if 0 <= k <= total_success and 0 <= a_total - k <= n - total_success
    )
    return F(num, comb(n, a_total))


def zero_success_upper95(n):
    """Cận trên 95% một phía cho tỉ lệ thành công thật khi thấy 0/n."""
    return 1 - 0.05 ** (1 / n)


def pause_kept(removed):
    return 1 - removed


def protected_window_ratio():
    """Cửa sổ đề xuất (1s+1s) so với cửa sổ gốc (0s+1s)."""
    return F(1 + 1, PROTECT_BEFORE_S + PROTECT_AFTER_S)


def toy_pause_cut(pause_rows, protect_after_rows, event_row_offset=0):
    """Đồ chơi: người vận hành dừng pause_rows hàng trước sự kiện gripper.

    Pause rule cắt toàn bộ đoạn đứng yên; bảo vệ chỉ áp sau sự kiện nên
    hàng ngay trước sự kiện (tín hiệu 'sắp đóng/mở') bị xóa bất kể
    protect_after_rows lớn bao nhiêu. Trả về số hàng ngữ cảnh trước sự
    kiện còn lại.
    """
    kept_before = max(0, event_row_offset - pause_rows)
    return kept_before  # bảo vệ phía sau không cứu được phía trước


def rounding_denominators(pct_text, max_n=400):
    """Mẫu số nhỏ nhất có thể làm tròn thành tỉ lệ in trong abstract.

    pct_text dạng '49' (nguyên) hoặc '5.6' (một thập phân).
    """
    if "." in pct_text:
        target, tol = F(pct_text), F(1, 20)
    else:
        target, tol = F(pct_text), F(1, 2)
    for n in range(1, max_n + 1):
        for k in range(n + 1):
            if abs(F(k * 100, n) - target) < tol:
                return n, k
    return None
