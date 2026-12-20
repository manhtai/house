# 06 · Vận hành và theo dõi hằng ngày

[← 05 Hệ thống điện của nhà](05-he-thong-dien-nha.md) · [Mục lục khóa học](../README.md) · Bài sau: [07 Bảo trì →](07-bao-tri.md) · [English](../en/06-daily-use.md)

Hệ thống chạy tốt thì hằng ngày không cần anh/chị làm gì cả. Việc của anh/chị là **nhận ra khi nó không còn giống lúc bình thường**, và muốn vậy thì phải biết lúc bình thường trông như thế nào.

## Ứng dụng và màn hình

Biến tần gửi dữ liệu qua wifi lên máy chủ (cloud) của hãng, và anh/chị xem trên ứng dụng điện thoại (ứng dụng nào tùy hãng: TBC). Màn hình trên biến tần cũng hiện các số liệu tức thời giống vậy. Để ý năm chỉ số sau:

| Chỉ số | Ý nghĩa | Dấu |
|---|---|---|
| **Công suất PV (PV power)** | Tấm pin đang phát ra bao nhiêu | luôn ≥ 0 |
| **Phụ tải (Load)** | Cả nhà đang dùng bao nhiêu (đo được cả nhà là nhờ CT) | luôn ≥ 0 |
| **Công suất pin (Battery power)** | Đang sạc hay đang xả | + đang sạc / − đang xả (hoặc ngược lại: xem theo hãng) |
| **SOC** | Mức sạc, % pin | 0–100 % |
| **Công suất lưới (Grid power)** | Đang mua điện của EVN | phần lớn thời gian trong ngày nên ~0; không bao giờ phát ngược |

Tại mọi thời điểm: **PV + lưới + pin xả = phụ tải + pin sạc + tổn hao.** Nếu các con số không khớp, có thể CT bị lắp sai chỗ.

Ở chế độ tự dùng (self-use), biến tần dùng điện mặt trời theo thứ tự sau:

```mermaid
flowchart LR
  PV["Điện mặt trời"] --> H["1 · Phụ tải trong nhà"]
  H -->|"dư"| B["2 · Sạc pin lưu trữ"]
  B -->|"pin đầy"| C["3 · Giảm công suất PV<br/>(chống phát ngược)"]
  N["Chiều tối / ban đêm"] --> D["Pin lưu trữ → nhà<br/>xả đến mức dự phòng"] --> G["Sau đó dùng lưới"]
```

Ứng dụng cũng hiện tổng theo ngày: **kWh sản xuất**, **kWh tiêu thụ**, **kWh mua từ lưới**. Con số cần theo dõi cho hóa đơn tiền điện là *mua từ lưới*.

## Thế nào là "bình thường"

Dưới đây là phác họa một ngày điển hình. Đường thực tế sẽ lởm chởm hơn, nhất là khi có mây.

**Ngày nắng (mùa khô)**
```
kW
 4 |         ___PV____
 3 |       _/         \___        PV lên từ 7–9 giờ sáng, đi ngang buổi trưa
 2 |      /   pin đang sạc  \     (bị cắt giảm khi pin đã đầy),
 1 | ___ /                   \___ giảm dần sau 3–4 giờ chiều
 0 +-----------------------------
   0   6   9   12   15   18   21  24 h
     SOC: 30% → 100% vào khoảng 1 giờ chiều → xuống đến mức dự phòng vào sáng hôm sau
     Lưới: ~0 cả ngày; có vài đỉnh nhỏ khi bếp từ hoặc lò nướng chạy vượt giới hạn của biến tần
```

**Ngày mưa (tháng 9–12)**
```
 PV: thấp và chập chờn, đỉnh 1–2 kW
 SOC: gần như không lên; có thể chạm mức dự phòng vào buổi tối
 Lưới: mua điện buổi tối và ban đêm; đây là bình thường, không phải lỗi
```

**Cúp điện**
```
 Lưới: 0, cảnh báo "grid lost" (mất lưới); cả nhà vẫn có điện
 Pin: cấp cho cả nhà (~0.3 kW ban ngày, 1.1–1.6 kW ban đêm khi bật máy lạnh); ban ngày PV sạc lại
 Lò nướng và bếp từ: tắt cho đến khi EVN có điện lại
```

## Kiểm tra: 2 phút mỗi tuần

1. Mở ứng dụng. Biến tần có đang **trực tuyến (online)** và không có cảnh báo nào không?
2. Sản lượng kWh từng ngày tuần qua có khớp với thời tiết không? Một ngày nắng mà thấp hẳn so với các ngày xung quanh, trời lại không mây, thì nên xem kỹ.
3. Trong tuần (mùa khô), SOC có lên đến 100 % ít nhất một lần không?
4. Lượng "mua từ lưới" có tương đương tháng trước không?

Mỗi tháng một lần, ghi lại chỉ số (kWh trên công tơ EVN, tổng kWh PV trên biến tần). So sánh tháng này với tháng trước, năm nay với năm trước là cách tốt nhất để phát hiện các vấn đề âm thầm, ví dụ tấm pin bị bẩn.

## Các thông số cài đặt nên biết

| Thông số | Khuyến nghị | Lý do |
|---|---|---|
| Chế độ hoạt động | Tự dùng (self-use) | Giảm tiền điện hằng ngày (bài 03) |
| Mức pin dự phòng (reserve SOC / backup SOC) | 20–30 %; 80–100 % trước khi có bão | Giữ điện cho lúc cúp điện (bài 04) |
| Giới hạn phát lên lưới (export limit) | 0 W (chống phát ngược) | Cho đến khi EVN chấp thuận phát lên lưới |
| Công suất sạc từ lưới | Tắt, hoặc ≤ ~3 kW nếu dùng TOU | Giữ TĐ-T1 dưới mức aptomat tổng 50 A |
| Khung giờ (time-of-use, TOU) | Tắt khi dùng giá sinh hoạt | Với biểu giá bậc thang thì không tiết kiệm được gì |

**Đừng tự chỉnh các mục sau** (chỉ đơn vị lắp đặt): tiêu chuẩn lưới / quốc gia (Viet Nam), giới hạn điện áp và tần số lưới, loại pin và giao thức BMS, chiều và tỉ số CT, cấu hình chuỗi pin PV, và cập nhật phần mềm điều khiển (firmware). Cài sai ở đây có thể làm hỏng pin lưu trữ, vi phạm quy định đấu nối lưới, hoặc làm cả hệ thống ngừng chạy.

## Tự kiểm tra

1. Trời nắng, 2 giờ chiều, mà công suất lưới đang hiện mua 1.5 kW. Có thể do đâu?
2. Con số nào trong ngày ảnh hưởng nhiều nhất đến hóa đơn EVN?
3. Trước khi có bão, anh/chị nên chỉnh gì?

<details><summary>Đáp án</summary>

1. Có một tải lớn vượt quá khả năng của PV cộng giới hạn xả của pin (bếp từ và lò nướng chạy cùng lúc), hoặc pin đã chạm mức dự phòng vì trời âm u. Nếu không có tải lớn nào đang chạy, có thể CT bị lắp sai.
2. kWh mua từ lưới.
3. Nâng mức pin dự phòng (hoặc chuyển sang chế độ dự phòng) để pin đầy khi mất điện.
</details>
