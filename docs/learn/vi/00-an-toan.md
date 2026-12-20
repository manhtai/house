# 00 · An toàn là trên hết

[Mục lục khóa học](../README.md) · Bài sau: [01 Điện cơ bản →](01-dien-co-ban.md) · [English](../en/00-safety.md)

Anh/chị sẽ không tự tay làm phần kỹ thuật, nhưng anh/chị là người quyết định khi nào tắt hệ thống, ai được phép mở thiết bị, và công việc có được làm an toàn hay không. Bài này đứng đầu vì hệ thống điện mặt trời có pin lưu trữ (solar + battery) khác điện nhà thông thường ở một điểm quan trọng: **tắt một aptomat (CB, breaker) chưa có nghĩa là đã an toàn.**

## Ba thứ vẫn còn điện

```mermaid
flowchart LR
  SUN["☀️ Ánh sáng ban ngày"] -->|"DC, tới khoảng 340 V"| PV["Tấm pin + dây DC"]
  PV --> INV["Biến tần hybrid"]
  BAT["Pin lưu trữ 16 kWh<br/>51.2 V DC"] <-->|"tới khoảng 120 A"| INV
  GRID["Lưới điện EVN"] --> INV
  INV -->|"230 V AC, kể cả khi mất điện"| ESS["TĐ-T1: cả nhà<br/>trừ bếp từ và lò nướng"]
```

1. **Tấm pin luôn phát điện DC khi có ánh sáng chiếu vào.** Tấm pin không có công tắc tắt. Ngay cả trời âm u, 8 tấm pin phía sau mắc nối tiếp vẫn cho khoảng 300–340 V DC trên dây về biến tần. Tắt biến tần (inverter) hay cầu dao cách ly DC (DC isolator) chỉ ngắt dòng điện; đoạn dây từ tấm pin đến cầu dao cách ly vẫn có điện suốt ban ngày.
2. **Pin lưu trữ lúc nào cũng có điện.** 51.2 V nghe thì thấp, nhưng khi bị chập, pin có thể đẩy ra hơn 100 A, đủ làm hàn dính cờ lê và gây cháy. Aptomat riêng của pin chỉ cách ly pin khỏi biến tần, còn các cọc đấu dây ngay trên khối pin thì luôn có điện.
3. **Ngõ ra dự phòng (backup output) vẫn có điện khi cúp điện.** Đó chính là mục đích của nó. Khi EVN cắt điện, hoặc khi anh/chị tắt aptomat tổng của TĐ-T1, mọi mạch điện trong nhà, trừ bếp từ và lò nướng, **vẫn có điện**, lúc này lấy từ pin. Thợ điện làm trên các mạch này phải cách ly cả biến tần, không chỉ cắt nguồn EVN.

Điện DC cũng khó ngắt hơn AC: điện AC đi qua mức 0 V 100 lần mỗi giây nên hồ quang (arc) tự tắt; điện DC thì không, nên hồ quang DC có thể cháy mãi. Vì vậy cầu dao cách ly DC và cầu chì DC là loại thiết bị chuyên dụng, và không bao giờ được rút jack nối tấm pin (PV connector) khi đang có dòng.

## Các cầu dao, công tắc trong ngôi nhà này

> **Trong ngôi nhà này** — mở [mô hình 3D](https://manhtai.github.io/house/), bật lớp "Battery" và "Cables", rồi bấm vào các đối tượng có tên dưới đây.

| Thiết bị đóng cắt | Vị trí | Đối tượng trong mô hình |
|---|---|---|
| Cầu dao cách ly AC của biến tần và cầu dao cách ly DC phía tấm pin | Sân thượng trước, tường B, trong hộp IP65 có khóa phía trên biến tần (cao khoảng 1.8 m so với sàn sân thượng; giữ chìa khóa cùng thẻ hướng dẫn tắt hệ thống) | `breaker_box_ip65` |
| Bật/tắt biến tần | Trên biến tần (nút bấm, hoặc trong ứng dụng) | `hybrid_inverter` |
| Aptomat / công tắc nguồn của pin | Trên khối pin, mặt trước | `battery_LFP_16kWh` |
| Aptomat cấp cho cổng GRID của biến tần | Trong tủ điện tổng (main switchboard) TĐ-T1, phòng khách, tường A, cạnh cửa chính | `main_switchboard_TD_T1` |
| Công tắc chuyển nguồn (bypass / changeover switch) | Cạnh TĐ-T1, phía trên hộp nhỏ chỉ dùng lưới của bếp từ và lò nướng | `bypass_changeover_switch`, `grid_only_box` |
| Aptomat tổng nguồn EVN | Aptomat tổng MCB-2P 50 A của TĐ-T1 (đồng hồ và aptomat của EVN nằm trên trụ điện, cao khoảng 6 m; không thuộc quyền của nhà mình) | — |

Yêu cầu bên lắp đặt **dán nhãn cho từng thiết bị đóng cắt** bằng tiếng Anh và tiếng Việt, ghi rõ chức năng và thứ tự trong quy trình tắt, đồng thời dán một bản in thẻ chủ nhà (xem [mục lục](../README.md)) cạnh TĐ-T1 và cạnh biến tần.

## Thứ tự tắt an toàn

Nguyên tắc: **ngắt dòng phía AC trước, rồi đến pin, cuối cùng mới cắt DC từ tấm pin.** Như vậy không có thiết bị nào bị cắt khi đang có dòng lớn chạy qua.

1. **Chuyển nhà sang lưới, rồi tắt AC:** gạt công tắc bypass 1 → 0 → 2 để cả nhà lấy điện thẳng từ EVN (xem [bài 05](05-he-thong-dien-nha.md)); nếu bỏ qua bước này, cả nhà sẽ mất điện, trừ bếp từ và lò nướng. Sau đó tắt cầu dao cách ly AC của biến tần trên sân thượng, và aptomat của biến tần trong TĐ-T1.
2. **Tắt biến tần:** bấm nút tắt trên biến tần hoặc dùng lệnh tắt trong ứng dụng.
3. **Tắt pin:** tắt aptomat / công tắc nguồn của pin.
4. **Cắt DC từ tấm pin:** gạt (các) cầu dao cách ly DC về OFF (một cái cho chuỗi pin phía sau, sau này thêm cái thứ hai cho chuỗi pin phía trước).
5. **Đợi 5–10 phút** rồi mới cho ai mở biến tần: tụ điện (capacitor) bên trong vẫn còn tích điện. Thời gian chính xác in trên nhãn biến tần (TBC, khi đã chọn được model).

Ghi nhớ: sau bước 4, đoạn dây từ tấm pin **đến** cầu dao cách ly DC vẫn có điện khi trời sáng.

## Thứ tự bật an toàn

Làm ngược lại, trừ khi sách hướng dẫn của biến tần nói khác (khi đó làm theo sách):

1. Bật aptomat / công tắc nguồn của pin, đợi pin tự kiểm tra xong.
2. Bật (các) cầu dao cách ly DC phía tấm pin.
3. Bật biến tần.
4. Bật cầu dao cách ly AC, rồi bật aptomat của biến tần trong TĐ-T1.
5. Chỉ gạt công tắc bypass về "biến tần" (2 → 0 → 1) sau khi biến tần báo hoạt động bình thường.

## Những việc không bao giờ tự làm, và không để ai làm

- Tự mở biến tần, pin, hay hộp cầu dao cách ly. Bên trong vẫn có điện DC và năng lượng tích trữ, kể cả khi đã "tắt".
- Rút jack nối tấm pin (jack MC4) hoặc dây pin khi đang có dòng.
- Xịt nước rửa biến tần, pin hoặc cầu dao cách ly. Chỉ lau khô.
- Đặt đồ lên nóc pin hoặc chắn trước khe thông gió của biến tần.
- Để ai khoan vào tường B hoặc sàn gần biến tần mà không xem bản vẽ ME: có một ống thoát nước mưa đi âm trong tường B tại x ≈ 13.6, và một ống thoát nước mưa đi dưới sàn sân thượng dọc tường B, xuống tầng dưới tại x ≈ 15.03.
- Dùng nước dập đám cháy pin ở khoảng cách gần. Hãy rời sân thượng, đóng cửa, gọi 114 và báo đó là pin lithium. LFP là loại pin lithium an toàn nhất, nhưng vẫn có thể cháy.

## Những câu cần hỏi thợ điện khi làm trên hệ thống

- "Anh đã cắt những thiết bị nào, và hệ thống đã được cách ly khỏi cả EVN **lẫn** pin chưa?"
- "Anh đã đo kiểm tra hết điện bằng đồng hồ trước khi chạm vào chưa?"
- "Đoạn dây DC giữa tấm pin và cầu dao cách ly vẫn còn điện phải không? Anh xử lý chỗ đó thế nào?"

## Tự kiểm tra

1. Anh/chị tắt aptomat tổng của TĐ-T1. Mạch tủ lạnh có mất điện không?
2. Vì sao phải tắt phía AC trước khi cắt cầu dao cách ly DC?
3. Đang giữa trưa và cầu dao cách ly DC ở vị trí OFF. Dây trên mái có điện không?
4. Cầu dao cách ly AC của biến tần nằm ở đâu?

<details><summary>Đáp án</summary>

1. Không. Tủ lạnh (P4) nằm trên thanh cái của TĐ-T1, được biến tần giữ điện bằng pin.
2. Để khi cắt cầu dao cách ly DC thì dòng qua nó rất nhỏ hoặc bằng không, tránh hồ quang DC.
3. Có. Tấm pin luôn tạo ra điện áp khi có ánh sáng; cầu dao cách ly chỉ ngắt mạch ở phía biến tần.
4. Trên tường B của sân thượng trước, trong hộp IP65 có khóa phía trên biến tần (`breaker_box_ip65`).
</details>
