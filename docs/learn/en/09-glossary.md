# 09 · Glossary EN ↔ VI

[← 08 Alarms](08-alarms.md) · [Course index](../README.md) · [Tiếng Việt](../vi/09-thuat-ngu.md)

The same table is in the Vietnamese version. "L" is the lesson where the term is explained.

```mermaid
flowchart LR
  PV["Panels<br/>Tấm pin"] -->|DC| INV["Hybrid inverter<br/>Biến tần hybrid"]
  BAT["Battery<br/>Pin lưu trữ"] <-->|DC| INV
  GRID["Grid<br/>Lưới điện EVN"] <-->|AC| INV
  INV -->|AC| LOAD["Loads<br/>Phụ tải"]
```

| English | Tiếng Việt | Meaning | L |
|---|---|---|---|
| Voltage (V) | Điện áp (vôn) | Electrical "pressure" | 01 |
| Current (A) | Dòng điện (ampe) | Electrical "flow" | 01 |
| Power (W, kW) | Công suất | Rate of energy use, V × A | 01 |
| Energy (kWh) | Điện năng (số điện, kWh) | Power × time; what EVN bills | 01 |
| AC | Điện xoay chiều | Grid and appliance power, 230 V 50 Hz | 01 |
| DC | Điện một chiều | Panel and battery power | 01 |
| Cable cross-section (mm²) | Tiết diện dây | Copper size; bigger carries more current | 01 |
| Voltage drop | Sụt áp | Voltage lost along a long cable | 01 |
| MCB / circuit breaker | Aptomat, CB | Trips on overload or short circuit | 01 |
| RCD / RCBO | CB chống giật, CB chống dòng rò | Trips on leakage to earth (≥ 30 mA) | 01 |
| Earthing / earth rod | Tiếp địa / cọc tiếp địa | Safe path for fault current into the ground | 01 |
| Earth resistance | Điện trở tiếp địa | Quality of the earthing, target ≤ 4 Ω | 07 |
| Switchboard / distribution board | Tủ điện | Box of breakers; TĐ-T1 is the main one | 05 |
| Busbar | Thanh cái | Copper bar inside a board feeding the breakers | 05 |
| Solar panel / module | Tấm pin mặt trời | Turns light into DC | 02 |
| Watt-peak (Wp, kWp) | Công suất đỉnh | Panel rating in lab conditions | 02 |
| Array | Dàn pin | All panels together | 02 |
| String | Chuỗi pin | Panels wired in series | 02 |
| In series / in parallel | Mắc nối tiếp / song song | Voltages add / currents add | 02 |
| Open-circuit voltage (Voc) | Điện áp hở mạch | Highest panel voltage | 02 |
| Short-circuit current (Isc) | Dòng ngắn mạch | Highest panel current | 02 |
| Vmp / Imp | Điện áp / dòng tại điểm công suất cực đại | Working voltage / current | 02 |
| Temperature coefficient | Hệ số nhiệt độ | How output changes with heat | 02 |
| Bypass diode | Đi-ốt bypass | Lets current skip a shaded part | 02 |
| Hot spot | Điểm nóng | Overheating cell, often from dirt or shade | 02 |
| Shading | Bóng che | Anything blocking light | 02 |
| Yield | Sản lượng điện | kWh produced per day / year | 02 |
| Degradation | Suy giảm công suất | Slow loss of output over years | 02 |
| Inverter | Biến tần, inverter | Converts DC ↔ AC | 03 |
| Hybrid inverter | Biến tần hybrid (hòa lưới có lưu trữ) | Inverter for panels + battery + grid | 03 |
| MPPT | Bộ dò điểm công suất cực đại (MPPT) | Gets the most power from a string | 03 |
| GRID port | Cổng lưới (GRID) | Connection to EVN | 03 |
| LOAD / BACKUP port | Cổng tải dự phòng (LOAD / BACKUP / EPS) | Output that stays on in outages | 03 |
| CT (current transformer) | Biến dòng (CT) | Clamp sensor measuring current | 03 |
| Smart meter | Đồng hồ thông minh (smart meter) | Sends whole-house readings to the inverter | 03 |
| Zero export | Chống phát ngược (zero export) | Never send power out to EVN | 03 |
| Curtailment | Cắt giảm công suất PV | Inverter turns PV down when not needed | 03 |
| Self-use mode | Chế độ tự dùng | Sun → house → battery → grid last | 03 |
| Backup mode | Chế độ dự phòng | Keep the battery full for outages | 03 |
| Time-of-use (TOU) | Chế độ theo khung giờ | Scheduled charge / discharge | 03 |
| Anti-islanding | Chống tách đảo | Disconnecting from EVN when it fails | 03 |
| Transfer time | Thời gian chuyển mạch | Gap when switching to backup | 03 |
| Overload | Quá tải | Load above the inverter's rating | 03 |
| LFP battery | Pin lithium sắt phốt phát (LFP, LiFePO₄) | Safe, long-life lithium chemistry | 04 |
| BMS | Hệ thống quản lý pin (BMS) | The battery's own protection computer | 04 |
| State of charge (SOC) | Mức sạc, % pin | How full the battery is | 04 |
| State of health (SOH) | Tình trạng sức khỏe pin (SOH) | Capacity left vs new | 07 |
| Depth of discharge (DoD) | Độ xả sâu | How much of the capacity is used | 04 |
| Usable capacity | Dung lượng sử dụng được | kWh you can actually use | 04 |
| C-rate | Tốc độ sạc/xả (C-rate) | Charge speed relative to size | 04 |
| Cycle life | Tuổi thọ chu kỳ | Number of full cycles in its life | 04 |
| Cell balancing | Cân bằng cell | Evening out the cells' charge | 04 |
| Reserve SOC | Mức pin dự phòng | Floor kept for outages | 04 |
| Round-trip efficiency | Hiệu suất sạc-xả | Energy out ÷ energy in (~85–90 %) | 04 |
| Tiered tariff | Biểu giá bậc thang | EVN household pricing by monthly kWh | 04 |
| Peak / off-peak | Giờ cao điểm / thấp điểm | Price periods on a TOU meter | 04 |
| Single-line diagram | Sơ đồ nguyên lý một sợi | One-line drawing of the system | 05 |
| Isolator | Cầu dao cách ly | Manual switch to cut a circuit for work | 00 |
| DC isolator | Cầu dao cách ly DC | Cuts the panel circuit at the inverter | 00 |
| Surge protective device (SPD) | Thiết bị chống sét lan truyền (SPD) | Absorbs lightning surges | 05 |
| Bypass / changeover switch | Công tắc chuyển nguồn (bypass) | Feeds the house from the inverter or straight from the grid | 05 |
| Backed-up circuits | Mạch có dự phòng | Circuits kept on in outages: here, all but the hob and oven | 05 |
| Conduit | Ống luồn dây | Pipe protecting cables | 05 |
| MC4 connector | Jack MC4 | Plug on solar cables | 07 |
| Insulation resistance (Riso) | Điện trở cách điện | Leakage test of cables, ≥ 1 MΩ | 07 |
| Thermal camera | Camera nhiệt | Finds hot connections | 07 |
| Torque | Lực siết (mô-men xoắn) | How tight a terminal screw is | 07 |
| Firmware | Phần mềm điều khiển (firmware) | Inverter / battery software | 07 |
| Arc fault | Lỗi hồ quang | Sparking at a bad connection | 08 |
| Derating | Giảm công suất do nhiệt | Output reduced when too hot | 08 |
