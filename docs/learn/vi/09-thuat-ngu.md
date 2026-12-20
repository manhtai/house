# 09 · Thuật ngữ VI ↔ EN

[← 08 Cảnh báo và lỗi](08-canh-bao-loi.md) · [Mục lục khóa học](../README.md) · [English](../en/09-glossary.md)

Bảng này cũng có trong bản tiếng Anh. Cột "Bài" là bài học giải thích thuật ngữ đó.

```mermaid
flowchart LR
  PV["Tấm pin<br/>Panels"] -->|DC| INV["Biến tần hybrid<br/>Hybrid inverter"]
  BAT["Pin lưu trữ<br/>Battery"] <-->|DC| INV
  GRID["Lưới điện EVN<br/>Grid"] <-->|AC| INV
  INV -->|AC| LOAD["Phụ tải<br/>Loads"]
```

| Tiếng Việt | English | Ý nghĩa | Bài |
|---|---|---|---|
| Điện áp (vôn) | Voltage (V) | "Áp lực" của dòng điện | 01 |
| Dòng điện (ampe) | Current (A) | "Lưu lượng" của dòng điện | 01 |
| Công suất | Power (W, kW) | Tốc độ dùng điện năng, V × A | 01 |
| Điện năng (số điện, kWh) | Energy (kWh) | Công suất × thời gian; thứ EVN tính tiền | 01 |
| Điện xoay chiều | AC | Điện lưới và điện cho thiết bị, 230 V 50 Hz | 01 |
| Điện một chiều | DC | Điện của tấm pin và pin lưu trữ | 01 |
| Tiết diện dây | Cable cross-section (mm²) | Cỡ lõi đồng; càng lớn tải dòng càng nhiều | 01 |
| Sụt áp | Voltage drop | Điện áp bị mất dọc theo đường dây dài | 01 |
| Aptomat, CB | MCB / circuit breaker | Nhảy khi quá tải hoặc ngắn mạch | 01 |
| CB chống giật, CB chống dòng rò | RCD / RCBO | Nhảy khi có dòng rò xuống đất (≥ 30 mA) | 01 |
| Tiếp địa / cọc tiếp địa | Earthing / earth rod | Đường dẫn an toàn cho dòng sự cố xuống đất | 01 |
| Điện trở tiếp địa | Earth resistance | Chất lượng của hệ tiếp địa, mục tiêu ≤ 4 Ω | 07 |
| Tủ điện | Switchboard / distribution board | Hộp chứa các aptomat; TĐ-T1 là tủ tổng | 05 |
| Thanh cái | Busbar | Thanh đồng trong tủ điện cấp điện cho các aptomat | 05 |
| Tấm pin mặt trời | Solar panel / module | Biến ánh sáng thành điện DC | 02 |
| Công suất đỉnh | Watt-peak (Wp, kWp) | Công suất danh định của tấm pin trong điều kiện phòng thí nghiệm | 02 |
| Dàn pin | Array | Toàn bộ các tấm pin | 02 |
| Chuỗi pin | String | Các tấm pin mắc nối tiếp | 02 |
| Mắc nối tiếp / song song | In series / in parallel | Điện áp cộng lại / dòng điện cộng lại | 02 |
| Điện áp hở mạch | Open-circuit voltage (Voc) | Điện áp cao nhất của tấm pin | 02 |
| Dòng ngắn mạch | Short-circuit current (Isc) | Dòng điện cao nhất của tấm pin | 02 |
| Điện áp / dòng tại điểm công suất cực đại | Vmp / Imp | Điện áp / dòng điện khi làm việc | 02 |
| Hệ số nhiệt độ | Temperature coefficient | Công suất thay đổi thế nào khi nóng lên | 02 |
| Đi-ốt bypass | Bypass diode | Cho dòng điện đi vòng qua phần bị che bóng | 02 |
| Điểm nóng | Hot spot | Cell bị quá nhiệt, thường do bụi bẩn hoặc bóng che | 02 |
| Bóng che | Shading | Bất cứ thứ gì chắn ánh sáng | 02 |
| Sản lượng điện | Yield | Số kWh phát ra mỗi ngày / mỗi năm | 02 |
| Suy giảm công suất | Degradation | Công suất giảm chậm qua các năm | 02 |
| Biến tần, inverter | Inverter | Chuyển đổi DC ↔ AC | 03 |
| Biến tần hybrid (hòa lưới có lưu trữ) | Hybrid inverter | Biến tần cho tấm pin + pin lưu trữ + lưới | 03 |
| Bộ dò điểm công suất cực đại (MPPT) | MPPT | Lấy được nhiều công suất nhất từ một chuỗi pin | 03 |
| Cổng lưới (GRID) | GRID port | Điểm đấu nối với EVN | 03 |
| Cổng tải dự phòng (LOAD / BACKUP / EPS) | LOAD / BACKUP port | Ngõ ra vẫn có điện khi cúp điện | 03 |
| Biến dòng (CT) | CT (current transformer) | Cảm biến dạng kẹp đo dòng điện | 03 |
| Đồng hồ thông minh (smart meter) | Smart meter | Gửi số liệu của cả nhà về biến tần | 03 |
| Chống phát ngược (zero export) | Zero export | Không bao giờ đẩy điện ra lưới EVN | 03 |
| Cắt giảm công suất PV | Curtailment | Biến tần giảm PV khi không cần dùng | 03 |
| Chế độ tự dùng | Self-use mode | Nắng → nhà → pin lưu trữ → lưới sau cùng | 03 |
| Chế độ dự phòng | Backup mode | Giữ pin luôn đầy cho lúc cúp điện | 03 |
| Chế độ theo khung giờ | Time-of-use (TOU) | Sạc / xả theo lịch giờ | 03 |
| Chống tách đảo | Anti-islanding | Tự tách khỏi lưới khi EVN mất điện | 03 |
| Thời gian chuyển mạch | Transfer time | Khoảng ngắt khi chuyển sang nguồn dự phòng | 03 |
| Quá tải | Overload | Tải vượt công suất định mức của biến tần | 03 |
| Pin lithium sắt phốt phát (LFP, LiFePO₄) | LFP battery | Loại pin lithium an toàn, tuổi thọ cao | 04 |
| Hệ thống quản lý pin (BMS) | BMS | Bộ máy tính bảo vệ riêng của pin lưu trữ | 04 |
| Mức sạc, % pin | State of charge (SOC) | Pin đang đầy đến đâu | 04 |
| Tình trạng sức khỏe pin (SOH) | State of health (SOH) | Dung lượng còn lại so với lúc mới | 07 |
| Độ xả sâu | Depth of discharge (DoD) | Dùng bao nhiêu phần dung lượng | 04 |
| Dung lượng sử dụng được | Usable capacity | Số kWh thực sự dùng được | 04 |
| Tốc độ sạc/xả (C-rate) | C-rate | Tốc độ sạc so với dung lượng pin | 04 |
| Tuổi thọ chu kỳ | Cycle life | Số chu kỳ sạc-xả đầy trong suốt vòng đời | 04 |
| Cân bằng cell | Cell balancing | Làm đều mức sạc giữa các cell | 04 |
| Mức pin dự phòng | Reserve SOC | Mức sàn giữ lại cho lúc cúp điện | 04 |
| Hiệu suất sạc-xả | Round-trip efficiency | Điện ra ÷ điện vào (~85–90 %) | 04 |
| Biểu giá bậc thang | Tiered tariff | Giá điện sinh hoạt EVN tính theo số kWh mỗi tháng | 04 |
| Giờ cao điểm / thấp điểm | Peak / off-peak | Các khung giá trên công tơ TOU | 04 |
| Sơ đồ nguyên lý một sợi | Single-line diagram | Bản vẽ hệ thống bằng một đường kẻ | 05 |
| Cầu dao cách ly | Isolator | Công tắc tay để ngắt một mạch khi sửa chữa | 00 |
| Cầu dao cách ly DC | DC isolator | Ngắt mạch tấm pin tại biến tần | 00 |
| Thiết bị chống sét lan truyền (SPD) | Surge protective device (SPD) | Hấp thụ xung sét | 05 |
| Công tắc chuyển nguồn (bypass) | Bypass / changeover switch | Cấp điện cho cả nhà từ biến tần hoặc thẳng từ lưới | 05 |
| Mạch có dự phòng | Backed-up circuits | Các mạch vẫn giữ điện khi cúp điện: ở nhà này là tất cả, trừ bếp từ và lò nướng | 05 |
| Ống luồn dây | Conduit | Ống bảo vệ cáp | 05 |
| Jack MC4 | MC4 connector | Đầu cắm trên cáp điện mặt trời | 07 |
| Điện trở cách điện | Insulation resistance (Riso) | Phép đo dòng rò của cáp, ≥ 1 MΩ | 07 |
| Camera nhiệt | Thermal camera | Tìm các mối nối bị nóng | 07 |
| Lực siết (mô-men xoắn) | Torque | Ốc cầu đấu được siết chặt đến mức nào | 07 |
| Phần mềm điều khiển (firmware) | Firmware | Phần mềm của biến tần / pin lưu trữ | 07 |
| Lỗi hồ quang | Arc fault | Đánh lửa tại mối nối kém | 08 |
| Giảm công suất do nhiệt | Derating | Công suất bị giảm khi quá nóng | 08 |
