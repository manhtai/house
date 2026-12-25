# 01 · Điện cơ bản

[← 00 An toàn](00-an-toan.md) · [Mục lục khóa học](../README.md) · Bài sau: [02 Tấm pin →](02-tam-pin.md) · [English](../en/01-electricity-basics.md)

Gần như toàn bộ khóa học xoay quanh bốn khái niệm: **vôn, ampe, oát và kilô-oát giờ (kWh)**. Nếu anh/chị giải thích được bốn khái niệm này cho người khác, thì phần còn lại của khóa học sẽ dễ.

## Hình dung bằng ống nước

Hãy tưởng tượng hệ thống dây điện như đường ống nước.

```mermaid
flowchart LR
  V["Vôn (V)<br/>= áp lực nước"] --> W["Oát (W)<br/>= làm được bao nhiêu việc mỗi giây<br/>W = V × A"]
  A["Ampe (A)<br/>= lượng nước chảy qua"] --> W
  W -->|"× số giờ"| KWH["kWh<br/>= tổng công đã làm<br/>(EVN tính tiền theo số này)"]
```

| Khái niệm | Hình ảnh ống nước | Đơn vị | Trong ngôi nhà này |
|---|---|---|---|
| **Điện áp (voltage)** | Áp lực đẩy nước đi | vôn (V) | Nguồn EVN: 230 V AC. Pin lưu trữ: 51.2 V DC. Chuỗi pin phía sau: khoảng 330 V DC khi đang phát. |
| **Dòng điện (current)** | Lượng nước chảy qua | ampe (A) | Aptomat tổng của TĐ-T1 nhảy khi vượt 50 A. |
| **Công suất (power)** | Áp lực × lưu lượng: hệ thống đang làm việc mạnh cỡ nào ngay lúc này | oát (W), kilô-oát (kW = 1000 W) | 230 V × 50 A ≈ **11.5 kW**, mức tối đa nhà có thể lấy từ EVN. |
| **Điện năng (energy)** | Tổng lượng nước đã chảy qua theo thời gian | kilô-oát giờ (kWh) | Pin chứa được **16 kWh**. Hóa đơn EVN tính theo kWh ("số điện"). |

**Công suất là tốc độ, điện năng là số lượng.** Ấm đun 1 kW chạy 2 giờ tốn 2 kWh. Tủ lạnh chỉ kéo khoảng 100–150 W, nhưng chạy suốt ngày, nên tốn khoảng 1–1.5 kWh mỗi ngày. Máy lạnh 9000 BTU khi chạy kéo khoảng 0.8–1 kW.

Cùng một công suất có thể ở dạng điện áp cao, dòng thấp, hoặc điện áp thấp, dòng cao. 6 kW là 26 A ở 230 V, nhưng khoảng 120 A ở 51.2 V của pin. Vì vậy dây pin phải to và phải thật ngắn (trong nhà này là 0.8 m), và tấm pin được mắc nối tiếp để nâng điện áp lên (bài 02).

## Điện AC và DC

- **Điện một chiều (DC)** chỉ chạy theo một chiều. Tấm pin và pin lưu trữ đều là điện DC.
- **Điện xoay chiều (AC)** đổi chiều 50 lần mỗi giây (50 Hz ở Việt Nam). EVN cấp điện AC, và mọi ổ cắm, thiết bị trong nhà đều dùng điện AC.

Nhiệm vụ của **biến tần (inverter)** là chuyển đổi qua lại giữa hai loại: biến điện DC từ tấm pin và pin lưu trữ thành điện 230 V AC cho nhà, và biến điện AC từ lưới thành DC để sạc pin. Bài 03 sẽ nói kỹ về nó.

## Dây dẫn nóng lên: tiết diện rất quan trọng

Dòng điện làm dây nóng lên. Dòng quá lớn so với cỡ dây thì lớp cách điện sẽ chảy. Dây có tiết diện lớn hơn (nhiều mm² đồng hơn) chịu được dòng lớn hơn.

> **Trong ngôi nhà này** (theo bản vẽ ME, tờ E 11)
> - Dây cấp nguồn EVN vào TĐ-T1: 2 × 10 mm², bảo vệ bằng aptomat tổng 50 A.
> - Từ TĐ-T1 lên tủ điện tầng 2 và tầng 3 (TĐ-T2, TĐ-T3): 2 × 6 mm², aptomat 32 A.
> - Tuyến dây mới từ TĐ-T1 lên biến tần (17.0 m, đi trên mặt tiền): một cáp 4 × 10 mm², hai lõi cho nguồn lưới vào và hai lõi cho ngõ ra dự phòng, cộng một dây tiếp địa.
> - Chuỗi pin về biến tần: 2 × 4 mm² dây chuyên dụng cho điện mặt trời, dài 22.6 m.

Dây dài còn bị mất một phần điện áp trên đường đi ("sụt áp", voltage drop), đó cũng là lý do tuyến dây lên biến tần được chọn cỡ dư.

## Aptomat, chống giật và tiếp địa

- **Aptomat (CB, MCB)** nhảy khi dòng quá lớn so với dây: quá tải hoặc ngắn mạch. Nó bảo vệ dây, không bảo vệ người.
- **CB chống giật / CB chống dòng rò (RCD / RCBO)** so sánh dòng đi ra trên một dây với dòng quay về trên dây kia. Nếu thất thoát hơn khoảng 30 mA (có thể là đang chạy qua người xuống đất), nó nhảy trong một phần nhỏ của giây. Nó bảo vệ người. Mạch bếp từ (P6) có RCBO 25 A.
- **Tiếp địa (earthing)** tạo đường an toàn cho dòng sự cố đi xuống đất thay vì đi qua người. Nhà này có 4 cọc tiếp địa ở sân trước (dài 2.4 m, mục tiêu ≤ 4 Ω), nối về TĐ-T1. Vỏ biến tần, khung pin lưu trữ, khung tấm pin và các giàn pergola kim loại đều phải được nối vào hệ tiếp địa này.

> **Trong ngôi nhà này** — trong mô hình 3D, bấm vào `earth_rod_1` … `earth_rod_4` (sân trước) và dây `cable_earth_TD_T1_to_rods`.

## Tự kiểm tra

1. Màn hình biến tần báo phụ tải của nhà là 2.3 kW. Dòng từ TĐ-T1 khoảng bao nhiêu ampe?
2. Khi cúp điện, cả nhà dùng trung bình 0.5 kW. Pin 16 kWh đầy sẽ dùng được bao lâu nếu không có nắng? (Lấy dung lượng sử dụng được khoảng 14.4 kWh; bài 04 giải thích vì sao.)
3. Thiết bị nào bảo vệ người chạm vào một thiết bị bị rò điện: aptomat (MCB) hay CB chống giật (RCD)?
4. Vì sao với cùng công suất, dây pin lại to hơn nhiều so với dây AC lên biến tần?

<details><summary>Đáp án</summary>

1. 2300 W ÷ 230 V = 10 A.
2. 14.4 kWh ÷ 0.5 kW ≈ 29 giờ (ở mức 1 kW thì gần 15 giờ).
3. CB chống giật (RCD hoặc RCBO). Aptomat chỉ nhảy khi quá dòng lớn.
4. Pin ở 51.2 V, nên cùng công suất cần dòng lớn hơn khoảng 4.5 lần so với ở 230 V.
</details>
