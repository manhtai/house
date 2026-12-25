# 04 · Pin lưu trữ LFP

[← 03 Biến tần hybrid](03-bien-tan-hybrid.md) · [Mục lục khóa học](../README.md) · Bài sau: [05 Hệ thống điện của nhà →](05-he-thong-dien-nha.md) · [English](../en/04-battery.md)

## Bên trong khối pin có gì

Pin lưu trữ (battery) là một khối gồm nhiều cell pin lithium sắt phốt phát (**LFP**, LiFePO₄). LFP là loại dùng cho nhà ở vì đây là loại pin lithium khó bắt lửa nhất và chịu được hàng nghìn chu kỳ sạc-xả. Mỗi cell 3.2 V; 16 cell mắc nối tiếp tạo thành **51.2 V** của cả khối. Trong khối pin còn có **BMS (hệ thống quản lý pin, battery management system)**: một máy tính nhỏ theo dõi điện áp và nhiệt độ của từng cell, và ngắt một công tắc nếu có gì vượt ngưỡng.

> **Trong ngôi nhà này** — `battery_LFP_16kWh`, là pin GoodWe GW16.1-BAT-LV-G10 trong báo giá SINPOWER: 470 × 245 × 895 mm, nặng 122 kg, kê trên đế cao 0.1 m, áp sát tường B của sân thượng trước, ngay cạnh cửa phòng thờ, nơi ít bị mưa tạt hơn. Cửa vẫn mở được 90°; cần lắp chặn cửa để cánh cửa không va vào pin. Khi không dùng thì đóng cửa lại để phía trước pin được thoáng. Lớp trong mô hình: "Battery".

## Các thuật ngữ trên datasheet

| Thuật ngữ | Ý nghĩa | Pin này |
|---|---|---|
| **Dung lượng danh định (nominal capacity)** | Tổng điện năng lưu trữ | 16 kWh (= 51.2 V × ~312 Ah) |
| **Dung lượng sử dụng được / DoD** | Lượng điện thực sự được phép dùng. DoD = độ xả sâu (depth of discharge). | ~90 % → khoảng **14.4 kWh** (kiểm tra datasheet) |
| **SOC** (mức sạc, state of charge) | Pin đang đầy bao nhiêu, 0–100 %, như đồng hồ xăng | Hiển thị trong ứng dụng |
| **C-rate** (tốc độ sạc/xả) | Tốc độ sạc/xả so với dung lượng. 0.5 C = từ đầy đến cạn trong 2 giờ. | 0.5 C ≈ 8 kW; thường biến tần mới là giới hạn |
| **Tuổi thọ chu kỳ (cycle life)** | Số chu kỳ sạc-xả đầy trước khi dung lượng còn khoảng 70–80 % | ~6000 chu kỳ ở DoD 80–90 %: khoảng 16 năm nếu mỗi ngày một chu kỳ |
| **Nhiệt độ hoạt động** | Sạc thường ở 0–50 °C, xả khoảng −10 đến 55 °C | Bền nhất ở 15–30 °C |

## Nên mua pin nào

Pin đặt ngoài trời, trên sân thượng có mái che nhưng vẫn bị mưa tạt và không khí mặn, nên phải là loại **dùng ngoài trời: IP65 trở lên**. Khi đó không cần tủ che. Ngoài ra có đề xuất lắp một vách lam nhôm ở phía đường để chắn phần lớn mưa tạt vào thiết bị (lớp "Louvred rain screen" trong trình xem 3D). Pin trong nhà (IP20/IP21, như Deye RW-F16, Deye SE-F16-E hay Dyness PowerBrick SC) rẻ hơn 10–15 triệu VND, nhưng phải đặt trong tủ ngoài trời IP55 có quạt thông gió, nên tốn lại khoản đó.

Hãy mua pin và biến tần hybrid theo **cặp được hãng biến tần chấp thuận**. Khi đó hai thiết bị giao tiếp qua dây BMS ổn định, và bảo hành áp dụng cho cả hai. Biến tần **6 kW** là đủ nếu khi cúp điện chỉ bật tối đa hai máy lạnh. Hãy kiểm tra ngõ ra dự phòng khi có lưới đạt ít nhất 40 A, vì cả nhà chạy qua biến tần. Bản GoodWe 6 kW đạt (40 A), và bản GoodWe 8 kW cũng không cho nhà dùng nhiều hơn.

| # | Pin | IP | Kích thước (mm), khối lượng | ≈ triệu VND | Biến tần | ≈ triệu VND | Vì sao |
|---|---|---|---|---|---|---|---|
| 1 | Solis IntelliHome-16kWh-OD | IP66 | 470 × 950 × 240, 126 kg | 55–61 | Solis S6-EH1P8K-L-PLUS | 27 | Đáp ứng mọi yêu cầu, và là cặp rẻ nhất |
| 2 | GoodWe GW16.1-BAT-LV-G10 | IP65 | 470 × 895 × 245, 122 kg | 56–58 | GoodWe GW6000-ES-C10 hoặc GW8000-ES-C10 (ES Uniq) | 19 (6 kW) / 34 (8 kW) | Dư thông số, cả cho dàn pin phía trước sau này; đã có báo giá đầu tiên (bên dưới) |
| 3 | Pylontech FB-L-16 | IP65, C5-M (chịu không khí mặn) | 435 × 900 × 240, 130 kg | 48–52 | Deye SUN-8K-SG05LP1-EU-SM2-P | 33 | Chịu được không khí mặn (tài liệu hướng dẫn của GoodWe cũng ghi C5-M, nhưng datasheet ghi là tùy chọn); có trong danh sách pin Deye chấp thuận |
| 4 | Deye SE-F16 Max | IP65 | 464 × 914 × 245, 118 kg | ? | Deye SUN-8K-SG05LP1-EU-SM2-P | 33 | Chưa có giá ở Việt Nam; chưa có trong danh sách của Deye |

Nơi bán: EPC Solar (Ngũ Hành Sơn), Sunrise Solar (Hoà Khánh) và SinSolar (Cẩm Lệ) ở Đà Nẵng, và Sunny Solar ở TP.HCM. Không dùng ngoài trời được: Deye RW-F16 (IP20, dù có nơi bán ghi IP65), Deye SE-F16-E và Dyness PowerBrick SC.

Giá thay đổi thường xuyên: nên lấy hai, ba báo giá. Hợp đồng cuối của SINPOWER (25/12/2026, 126,46 triệu VND gồm VAT, GoodWe 6 kW + 16 kWh + 8 × 640 W, chưa ký) được nhận xét trong [docs/quotes](../../quotes/2026-12-21-sinpower-goodwe-6kw.md) (tiếng Anh). Trước khi trả tiền, hãy yêu cầu:
- datasheet chính hãng, ghi rõ chuẩn IP và sạc được đến ít nhất 50 °C
- bảo hành có áp dụng khi lắp ngoài trời gần biển không, và vỏ có lớp sơn phủ chịu môi trường ven biển C4/C5 không
- số năm bảo hành và dung lượng cam kết khi hết bảo hành (ví dụ 70 % sau 10 năm)
- giá đã gồm VAT, vận chuyển và công khiêng lên tầng 3 chưa

Aptomat, cầu dao cách ly và thiết bị chống sét đặt cạnh pin thì cho vào một hộp IP65 có khóa, dây đi vào từ phía dưới.

## BMS bảo vệ pin như thế nào

```mermaid
flowchart TD
  C["Các cell (16 × 3.2 V)"] --> BMS["BMS theo dõi điện áp,<br/>dòng điện và nhiệt độ<br/>của từng cell"]
  BMS -->|"mọi thứ bình thường"| ON["Contactor đóng:<br/>pin sẵn sàng"]
  BMS -->|"quá nóng / quá lạnh /<br/>một cell quá cao hoặc quá thấp /<br/>dòng quá lớn"| OFF["Giới hạn dòng hoặc<br/>mở contactor"]
  BMS <-->|"dây tín hiệu CAN / RS485"| INV["Biến tần điều chỉnh<br/>sạc và xả"]
```

- BMS còn **cân bằng cell (cell balancing)**: kéo các cell về cùng mức sạc để một cell yếu không làm giới hạn cả khối pin. Việc cân bằng chủ yếu diễn ra khi pin gần 100 %, đó là một lý do pin nên được sạc đầy thường xuyên (một ngày nắng sẽ tự làm việc này).
- Nếu dây tín hiệu giữa pin và biến tần bị hỏng, hầu hết biến tần sẽ ngừng dùng pin và báo lỗi "BMS communication" (lỗi giao tiếp BMS, bài 08).

## Vì sao nhiệt độ là kẻ thù

Nhiệt làm cell lithium già nhanh hơn: theo kinh nghiệm, cứ mỗi 10 °C trên khoảng 25 °C thì tuổi thọ theo thời gian giảm gần một nửa. Đó là lý do khối pin được đặt sát tường B của sân thượng trước, tránh nắng chiều gắt hướng Tây-Tây Bắc, kê trên đế để nước trên sân thượng không chạm tới. Từ tháng 4 đến tháng 8, nắng sáng vẫn chiếu tới góc này, một phần xuyên qua mái polycarbonate trong, nên có đề xuất lắp một tấm che nắng không xuyên sáng ngay dưới mái (lớp "Battery sun shade" trong trình xem 3D). Vào tháng 6, tấm này giảm hơn một nửa lượng nắng chiếu lên pin. Giữ hai bên pin thông thoáng, và không bao giờ trùm phủ lên chính khối pin.

## Mức pin dự phòng khi mất điện

Ở chế độ tự dùng bình thường, mỗi tối biến tần dùng pin cho đến một ngưỡng do anh/chị cài: **mức pin dự phòng (reserve SOC)** (còn gọi là "backup SOC" hay "discharge cut-off"). Phần trên ngưỡng đó dùng để giảm tiền điện; phần dưới ngưỡng được giữ lại cho lúc mất điện.

- Mức dự phòng **20–30 %** giữ lại khoảng 3–5 kWh cho lúc EVN mất điện ban đêm: đủ cho tủ lạnh, đèn, wifi và quạt đến khi có nắng trở lại, hoặc khoảng 4–9 giờ nếu bật một máy lạnh phòng ngủ. Vào mùa nóng, hoặc khi dễ bị cúp điện, nâng lên khoảng 50 %.
- Nâng lên 80–100 % (hoặc chuyển sang chế độ dự phòng) trước bão hoặc trước lịch cắt điện của EVN.
- Khi pin đầy và không có nắng (14.4 kWh sử dụng được), cả nhà chạy được khoảng **18–26 giờ với một máy lạnh phòng ngủ và tủ lạnh** (0.55–0.8 kW), là trường hợp thường gặp, hoặc **12–17 giờ với hai máy lạnh** (0.85–1.2 kW). Trường hợp nào cũng đủ trọn một đêm. Nếu dùng quạt thay máy lạnh (0.25–0.4 kW) thì được khoảng **1.5–2 ngày**. Số liệu máy lạnh là giả định cho máy inverter; khi hệ thống chạy, xem lại trên ứng dụng.

## Sạc từ lưới buổi sáng, dùng buổi tối?

Về kỹ thuật thì được: chế độ theo khung giờ cho phép hẹn giờ sạc từ lưới. Có tiết kiệm hay không là tùy biểu giá điện:

- **Giá điện sinh hoạt của EVN là biểu giá bậc thang theo số kWh mỗi tháng, không theo giờ trong ngày.** Một kWh lúc 8 giờ sáng và 8 giờ tối giá như nhau, nên sạc từ lưới không tiết kiệm được gì mà còn mất khoảng 10–15 % do hao hụt khi sạc-xả qua pin.
- **Với công tơ theo khung giờ (3 giá)** thì có thể có lợi, nhưng chỉ khi chênh lệch giá lớn hơn chi phí của mỗi kWh đi qua pin:
  - hao mòn pin: ~45 triệu VND ÷ (6000 chu kỳ × 14.4 kWh) ≈ **500 VND/kWh**
  - hao hụt sạc-xả: ≈ **300–400 VND/kWh**
  - vậy cần **giá giờ cao điểm − giá giờ sạc ≥ khoảng 900–1000 VND/kWh**
- Giờ thấp điểm (giá rẻ) của EVN thường là ban đêm, không phải buổi sáng. Nếu sau này đổi biểu giá, hãy cài khung giờ sạc đúng giờ thấp điểm thật, giới hạn công suất sạc từ lưới khoảng 3 kW để không bao giờ làm quá tải aptomat tổng 50 A của TĐ-T1, và giữ nguyên mức pin dự phòng.
- Ngày nắng thì tấm pin vẫn sạc đầy pin miễn phí. Giá và khung giờ có thể thay đổi: hãy xem biểu giá EVN hiện hành trước khi quyết định.

## Tự kiểm tra

1. Ứng dụng báo SOC 25 % lúc 6 giờ sáng và mức dự phòng đang cài 25 %. Nếu EVN mất điện ngay lúc này thì sao?
2. Vì sao pin cần thỉnh thoảng được sạc đến 100 %?
3. Ở Đà Nẵng, điều gì làm giảm tuổi thọ pin này nhiều nhất?
4. Với giá điện sinh hoạt thông thường, có nên hẹn giờ sạc từ lưới lúc 6 giờ sáng không?

<details><summary>Đáp án</summary>

1. Cả nhà chạy bằng 25 % đó (khoảng 3.5–4 kWh) cộng với nắng buổi sáng.
2. BMS cân bằng cell chủ yếu khi pin đầy; nếu không, các cell lệch dần và dung lượng sử dụng được giảm đi.
3. Nhiệt độ: giữ pin trong bóng râm và thông thoáng.
4. Không. Giá điện như nhau cả ngày, nên chỉ mất thêm điện năng do hao hụt sạc-xả.
</details>
