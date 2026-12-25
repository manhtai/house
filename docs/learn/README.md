# Solar + battery course for this house · Khóa học điện mặt trời và pin lưu trữ cho ngôi nhà

A short course for the owner: enough to run the system day to day, follow what the electrician does, and know when to call them. It is built on this house's real layout. Every lesson points at objects in the [3D viewer](https://manhtai.github.io/house/).

Khóa học ngắn dành cho chủ nhà: đủ để vận hành hệ thống hằng ngày, hiểu thợ điện đang làm gì và biết khi nào cần gọi họ. Nội dung dựa trên chính ngôi nhà này; mỗi bài đều chỉ đến các đối tượng trong [mô hình 3D](https://manhtai.github.io/house/).

Each lesson takes about 10 minutes and ends with a self-check. Read them in order. · Mỗi bài khoảng 10 phút, cuối bài có câu hỏi tự kiểm tra. Nên đọc theo thứ tự.

| # | English | Tiếng Việt | In one line · Tóm tắt |
|---|---|---|---|
| 00 | [Safety first](en/00-safety.md) | [An toàn là trên hết](vi/00-an-toan.md) | What stays live, and the shutdown order · Những gì luôn có điện, thứ tự tắt máy |
| 01 | [Electricity basics](en/01-electricity-basics.md) | [Điện cơ bản](vi/01-dien-co-ban.md) | V, A, W, kWh, AC/DC, breakers, earthing · Vôn, ampe, oát, kWh, aptomat, tiếp địa |
| 02 | [Solar panels and strings](en/02-solar-panels.md) | [Tấm pin và chuỗi pin](vi/02-tam-pin.md) | Wp, strings, Voc/Isc, shade, yield in Đà Nẵng · Công suất đỉnh, chuỗi pin, bóng che, sản lượng |
| 03 | [The hybrid inverter](en/03-hybrid-inverter.md) | [Biến tần hybrid](vi/03-bien-tan-hybrid.md) | Ports, CT meter, zero export, modes, outages · Các cổng, CT, chống phát ngược, chế độ, mất điện |
| 04 | [The LFP battery](en/04-battery.md) | [Pin lưu trữ LFP](vi/04-pin-luu-tru.md) | SOC, BMS, heat, reserve, time-of-use maths · Mức sạc, BMS, nhiệt độ, mức dự phòng, sạc theo giờ |
| 05 | [This house's wiring](en/05-house-wiring.md) | [Hệ thống điện của nhà](vi/05-he-thong-dien-nha.md) | Single-line diagram, backed-up circuits, bypass switch · Sơ đồ một sợi, mạch có dự phòng, công tắc bypass |
| 06 | [Daily use and monitoring](en/06-daily-use.md) | [Vận hành hằng ngày](vi/06-van-hanh-hang-ngay.md) | Reading the app, what normal looks like, settings · Đọc ứng dụng, thế nào là bình thường, cài đặt |
| 07 | [Maintenance schedule](en/07-maintenance.md) | [Lịch bảo trì](vi/07-bao-tri.md) | Cleaning, yearly tests, typhoons, handover · Vệ sinh, kiểm tra hằng năm, sau bão, bàn giao |
| 08 | [Alarms and faults](en/08-alarms.md) | [Cảnh báo và lỗi](vi/08-canh-bao-loi.md) | Alarm families and what to do · Các nhóm lỗi và cách xử lý |
| 09 | [Glossary EN ↔ VI](en/09-glossary.md) | [Thuật ngữ Anh ↔ Việt](vi/09-thuat-ngu.md) | ~70 terms · khoảng 70 thuật ngữ |

The inverter and battery are the GoodWe models in SINPOWER's contract (not signed yet); details still to fill in are marked **TBC**. House facts come from [AGENTS.md](../../AGENTS.md) and `house_data.json`.
Biến tần và pin là các model GoodWe trong hợp đồng SINPOWER (chưa ký); các chi tiết còn thiếu được ghi **TBC** (sẽ bổ sung).

---

## Owner card · Thẻ chủ nhà

Print this, fill in the blanks, and stick one copy beside TĐ-T1 and one beside the inverter.
In ra, điền chỗ trống, dán một bản cạnh tủ TĐ-T1 và một bản cạnh biến tần.

**Shutdown · Tắt hệ thống**
1. Bypass switch 1 → 0 → 2 (GRID), then AC isolator (terrace) OFF + inverter breaker in TĐ-T1 OFF · Công tắc bypass 1 → 0 → 2 (LƯỚI), rồi cầu dao AC (sân thượng) và CB biến tần trong TĐ-T1: TẮT
2. Inverter OFF · Tắt biến tần
3. Battery breaker OFF · Tắt CB pin
4. PV DC isolator(s) OFF · Cầu dao DC tấm pin: TẮT
5. Wait 5–10 min before opening anything. Panel cables stay live in daylight. · Chờ 5–10 phút trước khi mở thiết bị. Dây từ tấm pin vẫn có điện khi trời sáng.

**Start-up · Khởi động:** battery → PV DC → inverter → AC → bypass 2 → 0 → 1 (unless the manual says otherwise) · pin → DC tấm pin → biến tần → AC → bypass 2 → 0 → 1 (trừ khi sổ tay hãng ghi khác)

**Inverter fault, keep the house on · Biến tần lỗi, vẫn giữ điện cho nhà:** bypass switch 1 → 0 → 2 (GRID). Back: 2 → 0 → 1. · Công tắc bypass 1 → 0 → 2 (LƯỚI). Trả lại: 2 → 0 → 1.

**Power cut · Cúp điện:** everything works except the hob and oven; no water heater, kettle or hair dryer while the ACs run · mọi thứ vẫn chạy, trừ bếp từ và lò nướng; không bật máy nước nóng, ấm đun nước, máy sấy tóc khi máy lạnh đang chạy

**Settings · Cài đặt:** self-use · reserve SOC 20–30 % (100 % before a typhoon) · zero export · grid charging off
Chế độ tự dùng · mức pin dự phòng 20–30 % (100 % trước bão) · chống phát ngược · tắt sạc từ lưới

**Fire or smoke · Cháy, khói:** leave, close the door, call **114**, say "lithium battery". · Rời khỏi, đóng cửa, gọi **114**, báo "pin lithium".

| | |
|---|---|
| Installer / electrician · Đơn vị lắp đặt / thợ điện | ____________________ ☎ ____________ |
| Inverter model + serial · Biến tần, số seri | ____________________ |
| Battery model + serial · Pin, số seri | ____________________ |
| Panels model · Tấm pin | 8 × Jinko JKM640N-66HL4M-BDV, 640 Wp (+ 4 later) |
| Monitoring app / login · Ứng dụng giám sát | ____________________ |
| Commissioning date · Ngày nghiệm thu | ____________________ |
