# 02 · Tấm pin và chuỗi pin

[← 01 Điện cơ bản](01-dien-co-ban.md) · [Mục lục khóa học](../README.md) · Bài sau: [03 Biến tần hybrid →](03-bien-tan-hybrid.md) · [English](../en/02-solar-panels.md)

## Tấm pin làm gì

Tấm pin mặt trời (solar panel, module) biến ánh sáng thành điện DC. Không có bộ phận chuyển động, không cần nhiên liệu; công suất phát ra đi theo ánh sáng gần như tức thì. Một đám mây bay ngang làm công suất tụt trong một giây, và cũng hồi lại nhanh như vậy.

**Công suất đỉnh (Wp, watt-peak)** là công suất của tấm pin trong điều kiện thử nghiệm chuẩn: nắng gắt (1000 W/m²) và nhiệt độ cell 25 °C. Trên mái thực tế hiếm khi có cả hai cùng lúc, nên một tấm 640 Wp thường chỉ cho 430–530 W vào buổi trưa trời trong, và thấp hơn nhiều vào ngày nhiều mây. Điều quyết định tiền điện là **số kWh mỗi ngày**, không phải con số Wp trên nhãn.

> **Trong ngôi nhà này**
> - **Dàn pin phía sau (hiện tại):** 8 × 640 Wp = **5.12 kWp**, đặt trên giàn pergola thép phía trên sân thượng sau, nghiêng 8°, quay về hướng Nam-Tây Nam (195°). Lớp trong mô hình: "Solar".
> - **Dàn pin phía trước (sau này):** 4 × 600 Wp = **2.4 kWp**, trên khung riêng đặt phía trên hai tường bên của sân thượng trước, cùng góc nghiêng và hướng. Lớp trong mô hình: "Front PV (later)".
> - Tấm pin phía sau: Jinko JKM640N-66HL4M-BDV, 2382 × 1134 × 30 mm, 32.4 kg.

## Chuỗi pin: các tấm mắc nối tiếp

Các tấm pin được đấu thành một dây gọi là **chuỗi pin (string)**: cực dương tấm này nối cực âm tấm kế tiếp. Khi mắc nối tiếp, **điện áp cộng dồn, dòng điện giữ nguyên**, giống như xếp pin nối nhau trong đèn pin.

```mermaid
flowchart LR
  P1["Tấm 1<br/>~41 V"] --- P2["Tấm 2"] --- P3["Tấm 3"] --- P4["…"] --- P8["Tấm 8<br/>~41 V"]
  P8 -->|"chuỗi ≈ 8 × 41 ≈ 330 V, ~15.5 A"| ISO["Cầu dao cách ly DC"] --> MPPT["MPPT 1 của biến tần"]
  F["Chuỗi phía trước<br/>4 tấm ≈ 175 V"] --> ISO2["Cầu dao cách ly DC 2"] --> MPPT2["MPPT 2 của biến tần"]
```

Vì sao mắc nối tiếp? Điện áp cao hơn thì cùng công suất cần dòng nhỏ hơn, nên dây nhỏ hơn và hao hụt ít hơn trên đoạn dây 22.6 m từ sân thượng sau đến biến tần.

## Các thông số trên nhãn tấm pin

Mỗi tấm pin đều có nhãn và bảng thông số kỹ thuật (datasheet). Bốn thông số mà thợ điện dùng (giá trị của tấm Jinko 640 Wp trong hợp đồng):

| Thông số | Ý nghĩa | Một tấm (điển hình) | Chuỗi 8 tấm phía sau |
|---|---|---|---|
| **Voc** — điện áp hở mạch (open-circuit voltage) | Điện áp khi không nối tải (mức cao nhất) | ~49.9 V | ~400 V |
| **Vmp** — điện áp tại điểm công suất cực đại | Điện áp khi đang phát | ~41.3 V | ~330 V |
| **Isc** — dòng ngắn mạch (short-circuit current) | Dòng khi hai đầu bị nối tắt (mức cao nhất) | ~16.3 A | ~16.3 A (như một tấm) |
| **Imp** — dòng tại điểm công suất cực đại | Dòng khi đang phát | ~14 A | ~14 A |

**Nhiệt độ làm các thông số thay đổi.** Tấm pin cho *điện áp cao hơn khi lạnh* và thấp hơn khi nóng (khoảng −0.25 đến −0.3 % mỗi °C, gọi là hệ số nhiệt độ). Buổi sáng trời trong và mát cho điện áp cao nhất; đó là mức dùng để kiểm tra điện áp vào tối đa của biến tần. Buổi trưa nóng cho điện áp thấp nhất; mức này phải luôn cao hơn điện áp MPPT tối thiểu của biến tần. Đà Nẵng hiếm khi lạnh dưới khoảng 15 °C, nên điện áp hở mạch của chuỗi phía sau cao nhất khoảng 410 V: điện áp vào tối đa phía tấm pin của biến tần phải từ 500 V trở lên (550–600 V thì dư an toàn). Chuỗi ngắn phía trước (4 tấm, khoảng 175 V khi phát, khoảng 150 V khi nóng) cần biến tần có MPPT làm việc được ở mức thấp hơn hẳn 150 V.

**Kiểm tra cả dòng điện.** Khoảng 16.3 A mỗi chuỗi là vượt mức mà một số biến tần đời cũ chấp nhận cho mỗi MPPT (có loại chỉ 13 A); một số tấm bản rộng và ngắn hơn cho tới khoảng 18 A. GW6000-ES-C10 nhận 20 A khi phát và 26 A ngắn mạch. Với biến tần khác, kiểm tra "dòng vào tối đa mỗi MPPT ≥ Isc của tấm pin".

## Bóng che và bụi bẩn

Trong một chuỗi, cùng một dòng điện phải đi qua tất cả các tấm. Nếu một tấm bị che, nó có thể kéo cả chuỗi xuống. Tấm pin có **đi-ốt bypass (bypass diode)** cho dòng đi vòng qua phần bị che, nên tổn thất nhỏ hơn trước đây, nhưng bóng che vẫn làm mất nhiều hơn hẳn so với diện tích bị che.

- **Bóng che (shading):** đây là lý do dàn pin phía trước được nâng lên trên đỉnh tường 12.0 m: nếu đặt ngang tầm giàn pergola, hai tường bên và lan can mái chính sẽ che bóng và làm mất khoảng 20–25 %.
- **Bụi và muối:** bụi, phân chim và không khí mặn từ biển để lại một lớp màng. Ở góc nghiêng thấp 8°, mưa chỉ rửa trôi được một phần. Dàn pin bẩn có thể mất 5–15 %; một bãi phân chim phủ lên một cell có thể gây **điểm nóng (hot spot)**, lâu dần làm hỏng cell.

## Sản lượng điện dự kiến ở Đà Nẵng

| | Các tháng nắng (≈ tháng 2–8) | Mùa mưa (≈ tháng 9–12) |
|---|---|---|
| Phía sau 5.12 kWp | 23–27 kWh/ngày | 13–16 kWh/ngày |
| Phía trước 2.4 kWp (sau này) | trung bình khoảng 9–9.5 kWh/ngày | |
| Cả hai, 7.5 kWp | 30–35 kWh/ngày | 18–22 kWh/ngày |

Sản lượng mỗi ngày dao động nhiều theo thời tiết. Hãy so sánh tháng này với cùng tháng năm trước, đừng so ngày này với ngày khác.

Tấm pin suy giảm công suất chậm: mỗi năm giảm khoảng 0.4–0.5 %, phần lớn bảo hành cam kết còn khoảng 85–88 % sau 25–30 năm.

## Tự kiểm tra

1. Báo giá ghi "5.12 kWp". Có nên kỳ vọng 5.12 kW lúc giữa trưa không?
2. Hai tấm pin mắc nối tiếp. Điện áp và dòng điện thay đổi thế nào?
3. Vì sao buổi sáng lạnh lại quan trọng khi chọn biến tần?
4. Một tấm pin dính bãi phân chim lớn. Vì sao nên xử lý sớm?

<details><summary>Đáp án</summary>

1. Không. Thường chỉ 3.7–4.3 kW lúc trưa trời trong, thấp hơn khi nóng hoặc trời mù. kWp là thông số trong phòng thí nghiệm.
2. Điện áp cộng lại; dòng điện giữ nguyên.
3. Tấm pin cho điện áp cao nhất khi lạnh; Voc của chuỗi lúc lạnh phải thấp hơn điện áp vào tối đa của biến tần.
4. Nó che một cell, làm giảm sản lượng của cả chuỗi và có thể tạo điểm nóng làm hỏng tấm pin.
</details>
