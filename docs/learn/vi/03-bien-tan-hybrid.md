# 03 · Biến tần hybrid

[← 02 Tấm pin](02-tam-pin.md) · [Mục lục khóa học](../README.md) · Bài sau: [04 Pin lưu trữ →](04-pin-luu-tru.md) · [English](../en/03-hybrid-inverter.md)

Biến tần là bộ não của cả hệ thống. Nó quyết định, nhiều lần mỗi giây, từng oát điện đi đâu: từ tấm pin vào nhà, nạp vào pin, xả từ pin ra, lấy từ lưới. "Hybrid" nghĩa là nó xử lý cùng lúc tấm pin **và** pin lưu trữ **và** lưới điện trong một thiết bị, nên còn gọi là biến tần hybrid (hybrid inverter) hay biến tần hòa lưới có lưu trữ.

## Bốn cổng kết nối

```mermaid
flowchart LR
  PV1["Chuỗi phía sau<br/>4.8 kWp"] -->|DC| M1["Ngõ vào PV / MPPT 1"]
  PV2["Chuỗi phía trước<br/>2.4 kWp (sau này)"] -->|DC| M2["Ngõ vào PV / MPPT 2"]
  subgraph INV["Biến tần hybrid"]
    M1
    M2
    B["Cổng BAT"]
    G["Cổng GRID"]
    L["Cổng LOAD / BACKUP"]
  end
  BAT["Pin LFP 16 kWh"] <-->|DC 51.2 V| B
  TD["Tủ điện tổng TĐ-T1<br/>(EVN)"] <-->|AC 230 V| G
  L -->|AC 230 V| ESS["Thanh cái TĐ-T1: cả nhà<br/>(qua công tắc bypass)"]
  CT["Đồng hồ thông minh CT<br/>trên dây tổng vào TĐ-T1"] -.->|dữ liệu RS485| INV
```

| Cổng | Chức năng |
|---|---|
| **PV / MPPT** | Nhận điện DC từ một chuỗi pin. **MPPT** (bộ dò điểm công suất cực đại, maximum power point tracker) liên tục điều chỉnh điện áp chuỗi để lấy được nhiều công suất nhất khi ánh sáng và nhiệt độ thay đổi. Có hai MPPT nghĩa là hai chuỗi được dò riêng, điều này quan trọng ở đây vì dàn phía sau và dàn phía trước khác nhau về kích thước, bóng che và điện áp. |
| **BAT** | Sạc và xả pin lưu trữ. Nó trao đổi với hệ thống quản lý pin (BMS) qua dây tín hiệu, nên biến tần biết được tình trạng và giới hạn của pin. |
| **GRID** | Nối với EVN qua TĐ-T1. Điện có thể đi vào (để chạy tải hoặc sạc pin). Khi đã cài chống phát ngược, điện không được phép đi ra. |
| **LOAD / BACKUP** | Cấp điện cho thanh cái của TĐ-T1: cả nhà, trừ bếp từ và lò nướng. Khi có lưới, nó cho điện lưới và điện mặt trời đi qua; khi mất điện, nó tiếp tục chạy bằng pin lưu trữ và tấm pin. |

## Đồng hồ thông minh CT: bù điện cho cả nhà

Bếp từ và lò nướng không nằm sau cổng LOAD. Để giảm tiền điện cho cả hai thiết bị này, và để giữ mức phát ngược bằng không, biến tần cần biết cả nhà đang tiêu thụ bao nhiêu. Một **biến dòng (CT, current transformer)** kẹp quanh dây tổng vào TĐ-T1 sẽ đo việc đó. Đồng hồ thông minh (smart meter) gửi số đo này về biến tần, và biến tần đẩy ra cổng GRID vừa đủ công suất để lượng điện lấy từ EVN gần bằng không.

**Chống phát ngược (zero export):** cũng số đo này giúp biến tần bảo đảm không có điện nào chạy *ngược ra* lưới EVN. Phát điện lên lưới khi chưa được EVN chấp thuận là không được phép, và đằng nào cũng không được trả tiền. Khi pin đã đầy mà nhà dùng ít, biến tần đơn giản là giảm công suất tấm pin xuống (cắt giảm công suất PV, curtailment). Anh/chị sẽ thấy điều này vào những buổi chiều nắng: công suất PV đi ngang dù trời trong. Đó là bình thường, không phải lỗi.

Nếu CT bị kẹp ngược chiều, biến tần sẽ tưởng nhà đang phát ra lưới trong khi thực tế đang lấy điện vào. Biểu hiện: pin xả hoặc sạc sai thời điểm, hoặc ứng dụng hiện số liệu vô lý. Đây là lỗi lắp đặt thường gặp; bài 08 sẽ nói đến.

## Các chế độ hoạt động

Mỗi hãng đặt tên khác nhau, nhưng ý tưởng giống nhau.

| Chế độ | Hoạt động thế nào | Khi nào dùng |
|---|---|---|
| **Tự dùng (self-use / self-consumption)** | Nắng → cấp cho nhà trước, dư → sạc pin, pin → cấp cho nhà buổi tối và ban đêm, chỉ lấy lưới khi cả hai không đủ. | Chế độ dùng hằng ngày của ngôi nhà này. |
| **Dự phòng / ưu tiên pin (backup)** | Giữ pin luôn đầy, chỉ dùng khi mất điện. | Trước bão hoặc trước khi EVN cắt điện theo lịch. |
| **Theo khung giờ (time-of-use, TOU)** | Cho phép cài giờ sạc từ lưới và giờ xả. | Chỉ có lợi khi dùng giá điện theo khung giờ (bài 04). |
| **Độc lập lưới (off-grid)** | Chạy không cần lưới. | Không dùng ở đây. |

## Khi mất điện

Khi lưới EVN mất, biến tần tách cổng GRID ra trong một phần nhỏ của giây (bắt buộc theo quy định: nó không bao giờ được phát điện ngược vào đường dây của EVN khi công nhân điện có thể đang sửa chữa, gọi là *chống tách đảo*, anti-islanding). Sau đó cổng LOAD tiếp tục cấp điện cho cả nhà từ pin và tấm pin.

- **Thời gian chuyển mạch (transfer time):** nhiều biến tần hybrid chuyển trong khoảng 10–20 ms, đủ ngắn để đèn hầu như không chớp và phần lớn máy tính, bộ phát wifi vẫn chạy. Một số loại chuyển không có khoảng ngắt nào. Xem datasheet ("switch time" / "UPS mode").
- Bếp từ và lò nướng, vốn **không** nằm sau cổng LOAD, sẽ mất điện cho đến khi EVN có điện lại.
- Ban ngày tấm pin vẫn sạc cho pin lưu trữ, nên nếu trời nắng thì mất điện vài ngày vẫn trụ được.

## Khi tải quá lớn

Biến tần nào cũng có giới hạn công suất ngõ ra dự phòng, cho phép vượt trong thời gian ngắn khi động cơ khởi động. Ví dụ, GoodWe GW6000-ES-C10 trong báo giá đầu tiên cấp 6.6 kVA (30 A) khi mất điện, 12 kVA trong 10 giây, và 40 A khi có lưới. Model TBC.

- **Khi có lưới:** phần tải của nhà vượt khả năng biến tần sẽ được bù từ lưới đi qua biến tần, tới giới hạn cho phép đi qua (pass-through) của nó. Không có gì bị tắt.
- **Khi mất điện:** nếu cả nhà đòi nhiều hơn công suất dự phòng của biến tần, hoặc nhiều hơn mức pin có thể cấp, biến tần sẽ ngắt ngõ ra dự phòng để tự bảo vệ (cảnh báo "overload", quá tải), chờ một lúc rồi thử lại. Nếu cứ tiếp tục cắm thêm tải, nó sẽ ngắt liên tục.

Đó là lý do bếp từ (P6) và lò nướng (P5) chỉ dùng điện lưới: riêng một bếp từ đã có thể kéo 3–4 kW. Mọi mạch còn lại đều có dự phòng, nên khi cúp điện cả nhà dùng chung ngõ ra dự phòng. Quy ước của nhà là khi cúp điện bật tối đa hai máy lạnh cùng lúc. Hai máy lạnh và tủ lạnh kéo khoảng 2–3 kW; bật thêm máy nước nóng, ấm đun nước hay máy sấy tóc là biến tần có thể ngắt.

> **Trong ngôi nhà này** — biến tần (`hybrid_inverter`) treo trên tường B của sân thượng trước, cạnh pin lưu trữ, phía trên là một hộp cầu dao IP65 có khóa (`breaker_box_ip65`) chứa các cầu dao cách ly và thiết bị chống sét. Tuyến dây của nó dài 17.0 m, đi xuống theo mặt tiền về TĐ-T1 (`cable_ac_TD_T1_to_inverter`). Bật lớp "Battery" và "Cables" trong mô hình 3D.

## Những điểm cần xem khi chọn biến tần (cùng bên lắp đặt)

- Hai MPPT, mỗi MPPT nhận dòng vào ≥ 16 A, và điện áp vào tối đa phía tấm pin từ 500 V trở lên (bài 02). Điện áp MPPT thấp nhất nên thấp hơn hẳn 150 V để sau này còn lắp được chuỗi phía trước.
- Hỗ trợ pin LFP 51.2 V, và có trong danh sách tương thích của hãng pin (để BMS của pin giao tiếp được).
- Công suất ngõ ra dự phòng ít nhất 5–6 kW, ngõ ra dự phòng khi có lưới ít nhất 40 A vì cả nhà chạy qua biến tần, và thời gian chuyển mạch ngắn.
- Vỏ dùng ngoài trời đạt IP54/IP55 trở lên, lớp sơn phủ chịu môi trường ven biển (sân thượng có mái che nhưng vẫn hở với mưa tạt và không khí mặn).
- Hỗ trợ chống phát ngược bằng CT / đồng hồ thông minh.
- Có đối tác bảo hành tại Đà Nẵng và ứng dụng hoặc tổng đài hỗ trợ tiếng Việt. Một biến tần tốt mà không có hỗ trợ tại chỗ là một lựa chọn tồi.

## Tự kiểm tra

1. CT trên TĐ-T1 giúp biến tần làm được gì?
2. 2 giờ chiều trời trong, pin đang 100 %, mà công suất PV thấp hơn nhiều so với kỳ vọng. Có phải lỗi không?
3. Khi mất điện, anh/chị bật cùng lúc ấm đun nước, bàn ủi và máy sấy tóc khi các máy lạnh phòng ngủ đang chạy, và cả nhà mất điện khoảng một phút. Chuyện gì đã xảy ra?
4. Vì sao biến tần phải tách khỏi lưới EVN khi mất điện?

<details><summary>Đáp án</summary>

1. Đo lượng điện cả nhà lấy từ lưới, để bù cho cả bếp từ và lò nướng, và để bảo đảm chống phát ngược.
2. Có lẽ không. Khi đã cài chống phát ngược và pin đầy, biến tần cắt giảm công suất tấm pin cho khớp với mức nhà đang dùng.
3. Ngõ ra dự phòng bị quá tải (hoặc pin chạm giới hạn dòng), nên biến tần ngắt ngõ ra rồi khởi động lại.
4. Để không đưa điện vào đường dây của EVN, vì có thể gây điện giật cho công nhân sửa đường dây (chống tách đảo).
</details>
