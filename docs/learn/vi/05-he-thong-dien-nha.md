# 05 · Hệ thống điện của nhà

[← 04 Pin lưu trữ LFP](04-pin-luu-tru.md) · [Mục lục khóa học](../README.md) · Bài sau: [06 Vận hành hằng ngày →](06-van-hanh-hang-ngay.md) · [English](../en/05-house-wiring.md)

Bài này ghép mọi thứ lại trên một sơ đồ, gọi là **sơ đồ nguyên lý một sợi** (single-line diagram): mỗi đường kẻ là một tuyến cáp, dù bên trong có bao nhiêu sợi dây. Thợ điện vẽ hệ thống theo cách này; đọc được sơ đồ này thì anh/chị cũng đọc được bản vẽ của họ.

## Toàn bộ hệ thống trên một trang

```mermaid
flowchart TD
  POLE["Cột điện EVN + công tơ<br/>(vỉa hè, cao ~6 m)"] -->|"cáp ngầm, 2 × 10 mm², 18.2 m"| MAIN
  subgraph TD1["Tủ điện tổng TĐ-T1 (phòng khách, tường trục A)"]
    MAIN["Aptomat tổng MCB-2P 50 A<br/>+ đồng hồ thông minh CT"] --> GO["Hộp chỉ dùng lưới<br/>P5 lò nướng · P6 bếp từ"]
    MAIN --> INVCB["CB cổng GRID của biến tần"]
    MAIN -.->|"đường bypass"| BYP
  end
  INVCB -->|"tuyến cáp mặt tiền, 17.0 m<br/>lưới vào 2 × 10 mm²"| ACISO
  subgraph TER["Sân thượng trước, tường trục B"]
    ACISO["Cầu dao cách ly AC<br/>(+ SPD AC)"] --> INV["Biến tần hybrid"]
    DCISO["Cầu dao cách ly DC<br/>+ SPD DC"] --> INV
    BAT["Pin LFP 16 kWh<br/>+ CB pin"] <--> INV
  end
  PV["Chuỗi pin sau 5.12 kWp<br/>(chuỗi trước 2.4 kWp, làm sau)"] -->|"2 × 4 mm², 22.6 m"| DCISO
  INV -->|"ngõ ra dự phòng, 2 × 10 mm²<br/>chung ống luồn dây"| BYP["Công tắc chuyển nguồn (bypass)<br/>INVERTER · OFF · GRID"]
  BYP --> ESS["Thanh cái TĐ-T1: mọi mạch còn lại<br/>P1 tầng 2 · P2 tầng 3 · P7/P8 phòng ngủ 1 + máy lạnh<br/>P3 ổ cắm · P4 tủ lạnh · P9 đèn · P10 máy bơm · P11 wifi"]
  CT["CT"] -.-> INV
  EARTH["4 cọc tiếp địa, ≤ 4 Ω"] --- MAIN
```

Dây lưới vào và dây dự phòng ra đi chung **một** ống luồn dây PVC sơn màu chạy dọc mặt tiền, cùng với dây tiếp địa và cáp dữ liệu của đồng hồ thông minh. Trong ống, đó vẫn là hai mạch riêng biệt.

**Tiếp địa: dùng lại hệ thống sẵn có của nhà.** Nhà đã có một vòng 4 cọc tiếp địa ở sân trước, nối về thanh tiếp địa của TĐ-T1 bằng cáp 10 mm². Hệ thống điện mặt trời không cần đóng thêm cọc: một dây tiếp địa mới (hợp đồng ghi 6 mm², nên dùng 10 mm²), đi chung trong ống trên mặt tiền, nối biến tần, pin lưu trữ, khung tấm pin và khung thép pergola về thanh tiếp địa đó. Dây tiếp địa của tủ điện tầng 3 chỉ 2.5 mm², quá nhỏ cho việc này nên không dùng. Trước khi đóng điện, thợ điện đo điện trở cọc (≤ 4 Ω) và kiểm tra thanh tiếp địa của TĐ-T1 có thật sự thông với các cọc.

**Hộp cầu dao.** Các cầu dao cách ly và thiết bị chống sét trên sân thượng nằm chung trong một hộp IP65 có khóa phía trên biến tần (`breaker_box_ip65`). Dây của biến tần đi lên hộp trong một đoạn ống ngắn (`cable_inverter_to_breaker_box`), và tuyến cáp về TĐ-T1 đi ra từ hộp này, nên cáp đi **qua** cầu dao cách ly AC và có thể ngắt biến tần ngay tại sân thượng. Mọi dây đều vào hộp từ phía dưới, qua ốc siết cáp và có võng chống nước; dây vào từ phía trên sẽ dẫn nước mưa vào hộp. Nhớ kiểm tra điểm này lúc bàn giao.

**Chống sét lan truyền (surge protective device, SPD).** Tấm pin đặt cao, lộ thiên, mà Đà Nẵng lại nhiều giông sét, nên phương án có bốn cái: một SPD DC ở mỗi đầu của đoạn cáp dài từ tấm pin (một cái trong hộp cầu dao trên tường sau của sân thượng sau, `pv_dc_isolator_spd_array_end`, và một cái trong hộp cầu dao IP65 phía trên biến tần), cùng một SPD AC tại TĐ-T1 và một tại cầu dao cách ly AC của biến tần. Hộp cầu dao ở sân thượng sau cũng cho phép cắt chuỗi pin ngay tại dàn pin. Một dây nối đất vàng-xanh, đi chung ống với cáp tấm pin (`cable_pv_dc_array_to_isolator`), nối đất khung thép pergola và khung của từng tấm pin. Mỗi SPD có một ô cửa sổ nhỏ, chuyển sang màu đỏ khi nó đã cắt sét xong và cần thay (bài 07).

## Mạch nào có điện dự phòng, mạch nào không

| Trên thanh cái TĐ-T1, qua biến tần (vẫn có điện khi cúp điện) | Trong hộp chỉ dùng lưới (mất điện khi cúp điện) |
|---|---|
| P1 tuyến cấp tầng 2: phòng ngủ chính, phòng ngủ 3, máy lạnh của hai phòng, phòng sinh hoạt chung | P5 lò nướng |
| P2 tuyến cấp tầng 3: phòng thờ, sân thượng, ổ cắm tầng 3 | P6 bếp từ |
| P7 / P8 phòng ngủ 1 và máy lạnh của phòng | |
| P3 ổ cắm phòng khách · P9 đèn phòng khách và bếp | |
| P4 tủ lạnh · P10 máy bơm nước · P11 điện nhẹ: wifi, camera | |

Số mạch lấy theo bản vẽ ME tờ E 11. Khi chuyển mạch bếp từ và lò nướng sang hộp mới, nhờ thợ điện dán nhãn hộp chỉ dùng lưới và công tắc bypass.

Bếp từ và lò nướng cũng được giảm tiền điện: nhờ CT, biến tần bù cho chúng từ nắng và pin lưu trữ chừng nào còn đủ; chúng chỉ mất điện khi cúp điện. Khi cúp điện, cả nhà dùng chung ngõ ra dự phòng của biến tần (bài 03), nên đừng bật máy nước nóng, ấm đun nước hay máy sấy tóc khi các máy lạnh đang chạy.

## Thiết bị nằm ở đâu

| Thiết bị | Vị trí | Đối tượng trong mô hình (viewer) |
|---|---|---|
| Công tơ EVN | Trên cột điện ngoài vỉa hè, thẳng hàng với tường A, cách cổng 3.5 m | `evn_meter_box` |
| TĐ-T1 | Phòng khách, tường trục A, cạnh cửa chính, cao 1.5 m | `main_switchboard_TD_T1` |
| Hộp chỉ dùng lưới (bếp từ, lò nướng) + công tắc chuyển nguồn | Ngay cạnh TĐ-T1 | `grid_only_box`, `bypass_changeover_switch` |
| Tủ điện phụ TĐ-T2 / TĐ-T3 | Mặt trước lõi cầu thang, tầng 2 và tầng 3 | `sub_board_TD_T2`, `sub_board_TD_T3` |
| Biến tần, hộp cầu dao | Sân thượng trước, tường trục B | `hybrid_inverter`, `breaker_box_ip65` |
| Pin lưu trữ | Sân thượng trước, góc trục B, đặt trên đế kê | `battery_LFP_16kWh` |
| Cọc tiếp địa | Sân trước | `earth_rod_1…4` |

## Cách dùng công tắc chuyển nguồn (bypass)

> **Chưa có trong hợp đồng.** Hợp đồng SINPOWER có bộ chuyển nguồn tự động (ATS) 100 A trong tủ điện, không có công tắc gạt tay này và hộp chỉ dùng lưới. Các bước dưới đây áp dụng khi đã lắp bypass bằng tay; nếu không, làm theo hướng dẫn của bên lắp đặt.

Công tắc chuyển nguồn là loại 3 vị trí: **1 = INVERTER, 0 = OFF, 2 = GRID**. Hai vị trí "đóng" được khóa liên động với nhau, nên ngõ ra biến tần và lưới điện không bao giờ bị nối chung.

- **Bình thường:** để ở vị trí 1. Cả nhà lấy điện qua cổng dự phòng của biến tần.
- **Biến tần báo lỗi hoặc cần bảo trì:** gạt về **0**, chờ vài giây rồi gạt sang **2**. Lúc này cả nhà lấy điện thẳng từ EVN, như trước khi lắp điện mặt trời. Mất chức năng dự phòng khi cúp điện cho đến khi gạt trở lại.
- **Trở lại bình thường:** chỉ khi biến tần đã hiện trạng thái hoạt động bình thường: 2 → 0 → 1.

Lúc bàn giao, tập thao tác một lần cùng đơn vị lắp đặt để quen tay.

## Tự kiểm tra

1. Biến tần báo lỗi và đã tắt. Tủ lạnh bắt đầu ấm. Anh/chị làm gì?
2. Những mạch nào vẫn có điện khi cúp điện ban đêm?
3. Cáp từ biến tần phải đi qua thiết bị nào trước khi vào ống luồn dây?
4. Ô cửa sổ nhỏ trên một SPD chuyển sang màu đỏ. Điều đó có nghĩa là gì?

<details><summary>Đáp án</summary>

1. Gạt công tắc chuyển nguồn 1 → 0 → 2 để cả nhà chạy bằng điện lưới, rồi gọi đơn vị lắp đặt.
2. Tất cả, trừ P5 (lò nướng) và P6 (bếp từ).
3. Qua cầu dao cách ly AC trong hộp IP65 phía trên biến tần.
4. SPD đã hấp thụ một xung sét và phải thay; nó không còn bảo vệ nữa.
</details>
