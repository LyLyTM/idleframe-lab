# idleframe-lab

Kiểm chứng số học chính xác (Fraction) các con số trong abstract
**Idle-Frame Removal Can Erase Gripper Events: A Data-Export Pitfall in
Vision-Language-Action Fine-Tuning** (arXiv:2612.46019, Xinlei Li, Jing
Du, Xian Li, nộp 29/12/2026). Chỉ đọc abstract chính thức, không chạy
mô hình gốc. Thư viện chuẩn thuần, 11 test, benchmark 6 bảng.

## Abstract in gì

Fine-tune policy vision-language-action trên demo teleoperation thường
bắt đầu bằng loại frame nhàn rỗi (tay gần như không động). Người vận
hành dừng tay trước sự kiện gripper, nên pause rule cắt demo ngay tại
sự kiện — kể cả khi exporter bảo vệ 1 giây sau mỗi lần gripper đổi
trạng thái. Trong export stacking/pouring, **49%/29% sự kiện gripper
bắt đầu trong 3 hàng quanh điểm cắt hoặc bị loại**, so với **5,6%/3,1%**
khi xuất lại không loại pause. Mô hình π0.5 fine-tune trên export đã
cắt dự đoán ít hơn hẳn các sự kiện bị ảnh hưởng trong replay vòng hở
(pouring close **45% vs 97%**; stacking release **53% vs 95%**). Pilot
trên tay UR12e: pouring đã cắt không bao giờ nhấc được lon (**0/5**;
xuất lại **5/10**), stacking đã cắt thả khối đúng đích **1/5** (xuất
lại **4/5**), giữ khối từ 46 giây trở lên. Nhóm đưa audit chạy trên dữ
liệu đã export trước huấn luyện, và quy tắc cửa sổ bảo vệ — **chưa thử
trong huấn luyện** — giữ 1 giây mỗi phía sự kiện gripper mà vẫn loại
**76–90%** thời gian pause. Abstract không in: mẫu số sự kiện/replay,
số demo, ngưỡng pause, seed/CI, hay timeout của lần giữ 46 giây.

## Phát hiện chính

1. **Hiệu ứng cắt lớn và quy được cho pause rule.** Stacking gấp
   8,75x nền (49 vs 5,6%, vượt 43,4 điểm), pouring gấp 9,35x (29 vs
   3,1%, vượt 25,9 điểm); 88,57%/89,31% phần bị ảnh hưởng quy được
   cho việc loại pause. Nhưng nền không loại pause vẫn còn 5,6%/3,1%
   sự kiện gần điểm cắt — sàn không phải 0, audit phải so với sàn này
   chứ không so với 0.
2. **Replay: bỏ sót gấp 18,33x/9,4x, nhưng mẫu số không in.** Pouring
   close bỏ sót 55% vs 3% (gấp 55/3), stacking release 47% vs 5% (gấp
   47/5); bản đã cắt chỉ đạt 46,39%/55,79% mức dự đoán của bản xuất
   lại. 45% có thể là 9/20 và 5,6% có thể là 1/18 — không mẫu số thì
   không đọc được sai số của các tỉ lệ này.
3. **Pilot robot chưa đủ lực thống kê.** Fisher một phía: pouring
   0/5 vs 5/10 cho p = 12/143 ≈ 0,0839; stacking 1/5 vs 4/5 cho
   p = 13/126 ≈ 0,1032 — cả hai trên 0,05. Riêng 0/5 vẫn tương thích
   tỉ lệ thành công thật tới 45,07% (cận trên 95% một phía). Mẫu số
   hai nhóm còn lệch nhau (5 vs 10 lần pouring) mà abstract không
   giải thích.
4. **Bất đối xứng là gốc lỗi, và đồ chơi chứng minh bảo vệ phía sau
   không cứu được.** Exporter gốc bảo vệ 0s trước + 1s sau; người vận
   hành dừng *trước* sự kiện nên ngữ cảnh "sắp đóng/mở" bị xóa bất kể
   bảo vệ phía sau dài bao nhiêu (đồ chơi: pause 30 hàng, bảo vệ sau
   0–1.000 hàng, ngữ cảnh trước còn 0). Quy tắc đề xuất 1s+1s gấp đôi
   cửa sổ bảo vệ.
5. **Giải pháp headline chưa có bằng chứng huấn luyện.** Cửa sổ bảo
   vệ loại 76–90% pause (giữ 24–10%) nhưng abstract nói rõ chưa thử
   trong huấn luyện: 0 con số replay/robot cho chính quy tắc được đề
   xuất. Con số 76–90% cũng không gắn đầu dải cho stacking/pouring.
6. **Giữ khối ≥46 giây không có thang.** Không timeout, không mẫu số,
   không phân bố thời gian giữ của bản xuất lại — 46 giây là cực trị
   hay trung vị không đọc được từ abstract.

## Chạy

```bash
python3 -m unittest test_idleframe_lab -v
python3 benchmark.py
```

## English summary

Exact-arithmetic (Fraction) audit of the abstract of arXiv:2612.46019.
Pause removal puts 49%/29% of gripper events within three rows of a cut
or drops them, 8.75x/9.35x the no-removal floor (5.6%/3.1%), with
88.6%/89.3% of the damage attributable to the pause rule. Open-loop
replay miss rates are 18.33x/9.4x higher for trimmed exports, but no
denominators are printed. The UR12e pilot (0/5 vs 5/10; 1/5 vs 4/5) is
underpowered: one-sided Fisher p = 0.0839 and 0.1032, and 0/5 is
compatible with a true success rate up to 45.07%. The proposed 1s+1s
protected window removes 76-90% of pause time but was not tested in
training. Standard library only, 11 tests, 6 benchmark tables.
