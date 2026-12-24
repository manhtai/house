# 07 · Lịch bảo trì

[← 06 Vận hành hằng ngày](06-van-hanh-hang-ngay.md) · [Mục lục khóa học](../README.md) · Bài sau: [08 Cảnh báo và lỗi →](08-canh-bao-loi.md) · [English](../en/07-maintenance.md)

Hệ thống điện mặt trời không có bộ phận chuyển động, nên bảo trì chủ yếu là **quan sát, vệ sinh, siết lại và đo kiểm**. Ở Đà Nẵng gần biển, hơi muối và độ ẩm là kẻ thù chính: chúng làm ăn mòn đầu nối, ốc vít, và để lại một lớp màng trên mặt kính.

Anh/chị sẽ không tự làm những việc này. Với mỗi việc, bài này nói rõ **thợ điện làm gì, vì sao, kết quả thế nào là đạt, và nên hỏi họ điều gì.** Ghi kết quả vào sổ theo dõi (mỗi lần kiểm tra một trang): số đo chỉ có ý nghĩa khi so với các lần trước.

## Lịch bảo trì tóm tắt

```mermaid
flowchart LR
  W["Hằng tuần<br/>xem ứng dụng 2 phút<br/>(anh/chị)"] --> M["Hằng tháng<br/>đi một vòng quan sát<br/>(anh/chị)"]
  M --> Q["3–6 tháng một lần<br/>vệ sinh tấm pin"]
  Q --> Y["Hằng năm<br/>thợ điện kiểm tra<br/>+ đo thử"]
  T["Sau mỗi cơn bão<br/>hoặc giông lớn"] --> Y
```

## Hằng tháng: tự đi một vòng (chỉ nhìn, không chạm)

- **Biến tần và pin lưu trữ:** không có đèn cảnh báo, không có mùi khét, không có tiếng rè lạ, khe thông gió thông thoáng, không để đồ đạc lên trên hoặc dựa vào pin.
- **Sân thượng:** không có nước đọng gần đế kê pin; mái polycarbonate phía trên còn nguyên vẹn.
- **Ống luồn dây và cáp:** ống trên mặt tiền không bị nứt, cáp không bị võng tuột khỏi kẹp, vỏ cách điện không bị gặm (chuột).
- **Cầu dao cách ly và SPD:** cần gạt ở vị trí bình thường, ô cửa sổ SPD màu xanh (không đỏ).
- **Tấm pin** (nhìn từ sân thượng sau và sân thượng trước): kính không nứt, không có nhiều phân chim, không có lá cây kẹt dọc mép thấp hoặc trong máng xối phía sau, và khi mưa ống xuống của máng xối cùng hai phễu thoát sàn sân thượng sau đều chảy thông (nhặt lá khỏi cầu chắn rác).

## 3–6 tháng một lần: vệ sinh tấm pin

| | |
|---|---|
| **Làm gì** | Xối bằng nước sạch hoặc nước mềm, dùng chổi mềm hoặc cây gạt nước. Không dùng xà phòng, không dùng máy xịt áp lực cao, không giẫm lên tấm pin. |
| **Khi nào** | Sáng sớm hoặc chiều muộn, khi mặt kính còn mát (nước lạnh tạt lên kính nóng có thể làm nứt kính). Làm thường xuyên hơn vào mùa khô và sau khi gần đó có làm đường bụi bặm. |
| **Vì sao** | Bụi và lớp màng muối làm giảm 5–15 % sản lượng; phân chim gây điểm nóng. Độ nghiêng 8° không đủ để mưa rửa sạch. |
| **Kết quả đạt** | Sau khi vệ sinh, sản lượng kWh của một ngày trời quang trở lại ngang với những ngày tương tự trước đó. |
| **Cách làm ở nhà mình** | Dàn pin sau không có lối đi. Người vệ sinh đứng trên mái chính, sau tường chắn mái cao 1.1 m phía sau, và rửa xuôi theo chiều dốc bằng cây chổi cấp nước dài khoảng 6 m, lấy nước từ vòi trên mái. Máng xối được dọn từ sân thượng sau. |
| **An toàn** | Dàn pin sau nằm phía trên giếng trời; dàn pin trước (làm sau) cao ~12.4 m so với sàn nhà, lại sát mép hở. Không ai được giẫm lên tấm pin. Ai phải với người ra ngoài hoặc trèo qua tường chắn mái thì phải đeo dây an toàn móc vào điểm neo ở mép mái. |

## Hằng năm: thợ điện kiểm tra

Yêu cầu làm các phép đo sau và ghi lại số liệu.

| Việc | Vì sao | Kết quả đạt | Hỏi họ |
|---|---|---|---|
| **Kiểm tra bằng mắt + camera nhiệt** trên tấm pin, cầu dao cách ly, aptomat và cầu đấu khi đang có tải | Mối nối lỏng hoặc bị ăn mòn sẽ nóng lên rất lâu trước khi hỏng | Không có điểm nào nóng hơn quá ~10 °C so với các bộ phận tương tự bên cạnh | "Cho tôi xem ảnh chụp camera nhiệt." |
| **Siết lại cầu đấu** (biến tần, cầu dao cách ly, pin lưu trữ, TĐ-T1 và hộp chỉ dùng lưới) đúng lực siết (torque) của nhà sản xuất | Nóng lên rồi nguội đi làm ốc lỏng dần theo thời gian; lỏng = nóng = nguy cơ cháy | Lực siết theo datasheet, đánh dấu sơn | "Anh siết những cầu đấu nào, lực siết bao nhiêu?" |
| **Đo điện trở cách điện (ISO / Riso)** từng chuỗi pin PV bằng đồng hồ đo cách điện (500 V hoặc 1,000 V) | Phát hiện vỏ cáp bị hỏng hoặc nước vào đầu nối trước khi gây lỗi hay giật điện | Tối thiểu ≥ 1 MΩ; hệ thống khỏe thường đo được hàng chục đến hàng trăm MΩ. Xu hướng giảm dần mới là điều đáng lo. | "Mỗi chuỗi đo được bao nhiêu, năm ngoái bao nhiêu?" |
| **Đo Voc và Isc** từng chuỗi | Phát hiện tấm pin chết, đầu nối kém, hoặc đi-ốt bypass bị hỏng | Voc lệch không quá ~5 % so với giá trị datasheet × số tấm (đã hiệu chỉnh theo nhiệt độ); Isc tương ứng với cường độ nắng lúc đo | "Voc có khớp với 8 tấm không? Cả hai chuỗi?" |
| Kiểm tra **jack MC4** | Không khí có muối làm ăn mòn; jack khác hãng cắm vào nhau sẽ bị nóng | Hai nửa cùng một hãng, không đổi màu, cắm khớp hẳn | "Các jack có cùng một hãng không?" |
| **Tình trạng SPD** (DC và AC) | SPD hao mòn dần mỗi lần hấp thụ xung sét | Tất cả ô cửa sổ màu xanh | "Có ô nào đỏ không? Đã thay chưa?" |
| **Đo điện trở tiếp địa** của 4 cọc tiếp địa, và kiểm tra thông mạch dây nối đất tới khung tấm pin, giàn pergola, biến tần và pin lưu trữ | Tiếp địa là thứ giúp sự cố được xử lý an toàn | ≤ 4 Ω (mục tiêu theo ME), mọi khung đều được nối đất | "Điện trở tiếp địa bao nhiêu? Các khung đã nối đất chưa?" |
| **Thử CB chống giật (RCD)** bằng nút test và bằng máy thử, kể cả **khi đang ở chế độ dự phòng** | CB chống giật phải nhảy ngay cả khi nguồn điện đến từ biến tần | Nhảy ở ≤ 30 mA trong khoảng ~40 ms (RCD dân dụng) | "Lúc cúp điện các CB chống giật có nhảy không?" |
| **Tình trạng pin lưu trữ** trong ứng dụng: chênh lệch điện áp giữa các cell, nhiệt độ, số chu kỳ, SOH | Phát hiện sớm cell yếu | Chênh lệch giữa các cell < ~30–50 mV lúc nghỉ, SOH giảm chậm | "SOH và độ chênh cell bao nhiêu? Nhật ký có cảnh báo gì không?" |
| **Firmware** của biến tần và pin lưu trữ | Sửa lỗi; đôi khi cần để hai thiết bị tương thích | **Chỉ** cập nhật lên phiên bản nhà sản xuất chấp thuận cho đúng cặp biến tần + pin này | "Anh có cập nhật không? Phiên bản nào?" |
| **Bulông và khung**: bulông giàn pergola, ray, kẹp, các điểm bắt trên đỉnh tường của khung phía trước, kẹp ống luồn dây trên mặt tiền | Gỉ sét và sức gió bão làm lỏng dần | Không có vệt gỉ, không có kẹp lỏng; sơn dặm lại chỗ cần | "Có chỗ nào gỉ không? Có siết lại gì không?" |
| **Quạt và tản nhiệt** của biến tần | Bụi và côn trùng làm bít đường giải nhiệt | Sạch, quạt chạy êm | — |

## Sau mỗi cơn bão hoặc giông lớn

1. Đứng ở chỗ an toàn quan sát: có tấm pin nào bị nứt, bị nhấc lên hoặc bị mất không? Khung có bị cong không? Ống luồn dây có bị rách không?
2. Có nước bên trong các hộp cầu dao cách ly, hoặc gần pin lưu trữ không?
3. Nếu có **bất kỳ** hư hại nào: tắt hệ thống theo đúng trình tự an toàn (bài 00) và gọi đơn vị lắp đặt trước khi bật lại.
4. Nếu không có hư hại, xem ứng dụng: chỉ số ISO có bình thường không (không có cảnh báo "insulation fault", lỗi cách điện)? Nước vào đầu nối sẽ lộ ra ở đây đầu tiên.

## Những gì cần hỏi đơn vị lắp đặt khi bàn giao

- Sơ đồ nguyên lý một sợi có ghi nhãn, vị trí cầu dao cách ly và SPD, và tuyến cáp thực tế đã thi công (hoàn công).
- Datasheet của tấm pin, biến tần và pin lưu trữ; giấy bảo hành và số serial đã đăng ký.
- Kết quả đo khi nghiệm thu (Voc, Isc, ISO, điện trở tiếp địa, RCD): đây là mốc so sánh cho mọi lần kiểm tra sau.
- Hướng dẫn trực tiếp cách tắt hệ thống, khởi động và dùng công tắc chuyển nguồn.
- Gọi ai khi cần, và bao lâu thì họ có mặt.

## Tự kiểm tra

1. Vì sao phải so chỉ số ISO năm nay với năm ngoái, chứ không chỉ so với mức tối thiểu 1 MΩ?
2. Vì sao nên vệ sinh tấm pin vào sáng sớm?
3. Phép kiểm tra nào cho biết một mối nối đã siết có còn bị nóng hay không?

<details><summary>Đáp án</summary>

1. Chỉ số giảm dần năm này qua năm khác cho thấy cách điện đang xuống cấp từ từ, rất lâu trước khi chạm mức tối thiểu.
2. Lúc đó mặt kính còn mát; nước lạnh tạt lên kính nóng có thể làm nứt kính, và lúc đó tấm pin cũng phát rất ít điện.
3. Quét bằng camera nhiệt khi đang có tải.
</details>
