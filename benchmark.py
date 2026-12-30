"""In 6 bảng kiểm chứng từ số liệu abstract arXiv:2612.46019."""
import idleframe_lab as lab


def main():
    print("Bảng 1 — Sự kiện gripper gần điểm cắt/bị loại")
    for name, t, b in (("stacking", lab.STACK_CUT, lab.STACK_CUT_BASE),
                       ("pouring", lab.POUR_CUT, lab.POUR_CUT_BASE)):
        print(f"  {name}: {float(t)*100:.1f}% vs nền {float(b)*100:.1f}%"
              f" = {float(lab.cut_ratio(t, b)):.4f}x, vượt"
              f" {float(lab.excess_pp(t, b)):.1f} điểm,"
              f" quy cho loại pause {float(lab.attributable_share(t, b))*100:.2f}%")

    print("Bảng 2 — Replay vòng hở pi0.5 (mẫu số không in)")
    for name, pair in (("pouring close", lab.REPLAY_POUR_CLOSE),
                       ("stacking release", lab.REPLAY_STACK_RELEASE)):
        print(f"  {name}: {float(pair[0])*100:.0f}% vs {float(pair[1])*100:.0f}%"
              f", đạt {float(lab.relative_hit(*pair))*100:.2f}% của bản xuất lại,"
              f" bỏ sót gấp {float(lab.miss_ratio(*pair)):.4f}x")

    print("Bảng 3 — Pilot UR12e và lực thống kê (Fisher một phía)")
    for name, (a, b) in (("pouring", lab.PILOT_POUR), ("stacking", lab.PILOT_STACK)):
        p = lab.fisher_one_sided(a[0], a[1], b[0], b[1])
        print(f"  {name}: trimmed {a[0]}/{a[1]} vs xuất lại {b[0]}/{b[1]}"
              f", p = {p} = {float(p):.4f} (> 0,05)")
    print(f"  0/5 vẫn tương thích tỉ lệ thành công thật tới"
          f" {lab.zero_success_upper95(5)*100:.2f}% (cận trên 95% một phía)")

    print("Bảng 4 — Cửa sổ bảo vệ đề xuất (chưa thử huấn luyện)")
    print(f"  gốc: {lab.PROTECT_BEFORE_S}s trước + {lab.PROTECT_AFTER_S}s sau;"
          f" đề xuất 1s+1s = gấp {lab.protected_window_ratio()}x cửa sổ")
    for r in lab.PAUSE_REMOVED:
        print(f"  loại {float(r)*100:.0f}% pause -> giữ {float(lab.pause_kept(r))*100:.0f}%")

    print("Bảng 5 — Mẫu số nhỏ nhất khớp làm tròn (abstract không in mẫu số)")
    for pct in ("49", "29", "5.6", "3.1", "45", "97", "53", "95"):
        n, k = lab.rounding_denominators(pct)
        print(f"  {pct}% có thể là {k}/{n} = {k*100/n:.2f}%")

    print("Bảng 6 — Đồ chơi bất đối xứng bảo vệ")
    for protect in (0, 10, 100, 1000):
        print(f"  pause 30 hàng, bảo vệ sau {protect} hàng ->"
              f" ngữ cảnh trước sự kiện còn {lab.toy_pause_cut(30, protect)} hàng")
    print(f"  giữ khối >={lab.HOLD_S}s: abstract không in timeout/mẫu số")


if __name__ == "__main__":
    main()
