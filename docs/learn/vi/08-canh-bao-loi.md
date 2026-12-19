# 08 · Cảnh báo và lỗi

[← 07 Bảo trì](07-bao-tri.md) · [Mục lục khóa học](../README.md) · Bài sau: [09 Thuật ngữ →](09-thuat-ngu.md) · [English](../en/08-alarms.md)

Mỗi hãng có bảng mã lỗi riêng, nhưng nguyên nhân phía sau thì chỉ có vài nhóm giống nhau. Khi ứng dụng hoặc màn hình biến tần hiện cảnh báo, hãy tìm nhóm của nó ở bảng dưới. Bảng mã riêng của hãng sẽ được điền vào mục cuối khi đã chọn biến tần.

Màn hình và ứng dụng thường hiện tên cảnh báo bằng tiếng Anh, nên bài này giữ nguyên tên tiếng Anh bên cạnh nghĩa tiếng Việt.

## Trước hết, ba câu hỏi

```mermaid
flowchart TD
  A["Có cảnh báo"] --> S{"Có khói, mùi khét,<br/>nóng bất thường, tia lửa,<br/>pin bị phồng?"}
  S -->|"có"| E["Rời khỏi sân thượng, đóng cửa lại.<br/>Nếu an toàn, ngắt CB biến tần trong TĐ-T1.<br/>Gọi 114 và đơn vị lắp đặt."]
  S -->|"không"| R{"Có tự hết<br/>trong vòng một giờ không?"}
  R -->|"có, một lần"| L["Ghi vào sổ theo dõi.<br/>Không cần làm gì thêm."]
  R -->|"không, hoặc cứ lặp lại"| C["Ghi lại mã lỗi, giờ, thời tiết.<br/>Chụp màn hình ứng dụng.<br/>Gọi đơn vị lắp đặt."]
```

Nhiều cảnh báo **tự hết**: biến tần phát hiện một tình trạng bất thường, dừng lại, chờ, rồi tự chạy lại khi tình trạng đó qua đi. Một cảnh báo trong ngày giông bão thì chưa nói lên gì; cùng một cảnh báo xuất hiện ngày nào cũng có thì chắc chắn có vấn đề.

## Các nhóm cảnh báo

| Nhóm (tên thường gặp) | Ý nghĩa | Chờ được không? | Báo gì cho đơn vị lắp đặt |
|---|---|---|---|
| **Grid lost / no grid / grid abnormal** (mất lưới / lưới bất thường) | Điện EVN bị cúp, hoặc điện áp hay tần số lưới vượt giới hạn | Được. Các mạch ưu tiên chạy bằng pin lưu trữ. Biến tần tự đấu nối lại, thường sau 1–5 phút. | Chỉ báo khi EVN đã có điện mà biến tần không đấu nối lại: lúc đó có thể CB cổng GRID hoặc tuyến cáp đang bị ngắt. |
| **Grid over-voltage / under-voltage** (quá áp / thấp áp lưới; hay gặp buổi tối) | Điện áp ngoài đường dây quá cao hoặc quá thấp; biến tần tự cắt để tuân thủ quy định lưới | Được, nếu thỉnh thoảng mới gặp | Nếu ngày nào cũng có: nhờ họ ghi lại điện áp; có thể là vấn đề phía EVN chứ không phải nhà mình. Đừng tự nới rộng giới hạn. |
| **ISO fault / insulation fault / low Riso** (lỗi cách điện / điện trở cách điện thấp) | Có dòng rò từ cáp PV xuống đất: vỏ cách điện hỏng, nước vào đầu nối, tấm pin bị nứt | PV ngừng phát; pin lưu trữ và lưới vẫn chạy. Chưa gấp về an toàn, nhưng đừng bỏ qua. | "Lỗi ISO, thường sau mưa / vào buổi sáng." Kiểu lặp lại này cho thấy nước vào đầu nối. |
| **Ground fault / GFCI / residual current** (chạm đất / dòng rò) | Có dòng rò xuống đất ở phía PV hoặc phía AC khi đang chạy | Giống lỗi ISO, nhưng gấp hơn nếu nhảy liên tục | Thời điểm và thời tiết; có nhảy ngay khi mặt trời lên không |
| **Arc fault (AFCI)** (lỗi hồ quang) | Biến tần "nghe" thấy tiếng lách tách của hồ quang: một mối nối DC bị lỏng hoặc cháy | **Không.** Để tắt, đừng reset đi reset lại | Gọi đến ngay; quét camera nhiệt toàn bộ các mối nối DC |
| **Over-temperature / derating** (quá nhiệt / giảm công suất do nhiệt) | Biến tần hoặc pin lưu trữ quá nóng; công suất bị giảm | Được, nếu là buổi chiều nắng nóng. Nếu hay bị: kiểm tra khe thông gió, nắng chiếu vào thiết bị | Bị bao nhiêu lần, vào giờ nào |
| **BMS communication lost / battery comm error** (mất liên lạc với BMS / lỗi giao tiếp pin) | Biến tần không "nói chuyện" được với pin lưu trữ nên ngừng dùng pin | Pin ngưng hoạt động, nhà chạy bằng PV và lưới | Có gì thay đổi không: vừa cập nhật firmware, có người làm việc gần dây cáp? |
| **Battery over/under voltage, cell imbalance, BMS protection** (pin quá áp / thấp áp, lệch cell, BMS bảo vệ) | BMS đã ngắt sạc hoặc xả để bảo vệ một cell | Để pin tự phục hồi. Nếu cứ lặp lại: gọi | SOC lúc xảy ra; SOH và độ chênh cell trong ứng dụng |
| **Overload / backup overload** (quá tải / quá tải ngõ dự phòng) | Các mạch ưu tiên đòi nhiều hơn mức ngõ ra dự phòng cấp được | Được, sau khi bớt tải | Lúc đó đang bật những thiết bị nào. Nếu không có tải lớn nào: có thể một thiết bị đang bị hỏng. |
| **PV over-voltage / PV input over-current** (quá áp / quá dòng ngõ vào PV) | Điện áp hoặc dòng của chuỗi pin vượt giới hạn của biến tần | Không, nếu lặp lại | Thường là lỗi thiết kế (chuỗi quá dài, hoặc biến tần không hợp với dòng của tấm pin) |
| **CT / meter fault**, hoặc số liệu lưới bất thường (lỗi CT / đồng hồ) | Đồng hồ thông minh bị mất kết nối, hoặc CT bị lắp ngược chiều | Được, nhưng sẽ không còn tiết kiệm, hoặc chống phát ngược có thể không hoạt động | "Lưới hiện đang phát ra trong khi nhà đang mua điện": CT bị lắp ngược |
| **SPD tripped** (SPD đã tác động; ô cửa sổ đỏ, hoặc có cảnh báo nếu có đấu dây báo) | Thiết bị chống sét lan truyền đã hấp thụ một xung sét | Được, nhưng lúc này không còn được bảo vệ | Thay ruột (cartridge) SPD |
| **Fan fault** (lỗi quạt) | Quạt giải nhiệt bị kẹt hoặc bị bít | Mùa hè thì không để lâu được | Vệ sinh hoặc thay quạt |
| **Biến tần offline trong ứng dụng** (không có cảnh báo) | Wifi hoặc thiết bị truyền dữ liệu (dongle) bị rớt; bản thân biến tần thường vẫn chạy | Được | Kiểm tra router trước, rồi đến dongle |

## Mùa bão: trước và sau

**Trước (khi có dự báo bão):**
1. Trước một ngày, đặt mức pin dự phòng lên 100 % (hoặc chuyển sang chế độ dự phòng), để pin đầy khi EVN cắt điện.
2. Dù vậy vẫn sạc đầy điện thoại và đèn sạc.
3. Dọn đồ đạc dễ bay ra khỏi cả hai sân thượng. Kiểm tra xem phía mở ra đường của sân thượng trước có để mưa tạt vào biến tần và pin lưu trữ không.
4. Không cần tắt hệ thống. Biến tần chịu được bão; nếu EVN mất điện, nó tự tách khỏi lưới.

**Sau:** làm theo mục "Sau mỗi cơn bão" ở [bài 07](07-bao-tri.md). Nếu đã tắt hệ thống, bật lại theo trình tự ở [bài 00](00-an-toan.md). Sau đó đặt mức dự phòng về lại 20–30 %.

## Mã lỗi riêng của hãng (điền khi đã chọn)

| Mã | Tên theo hãng | Thuộc nhóm nào ở trên | Ghi chú |
|---|---|---|---|
| TBC | | | |

## Tự kiểm tra

1. Cảnh báo "ISO fault" xuất hiện mỗi sáng sau mưa và hết trước 10 giờ. Nguyên nhân có thể là gì?
2. Anh/chị thấy "arc fault". Có nên reset không?
3. Ứng dụng báo "offline" nhưng đèn vẫn sáng và mức pin có thay đổi qua đêm. Có vấn đề gì?

<details><summary>Đáp án</summary>

1. Nước trong một đầu nối hoặc cáp DC, khô dần khi trời ấm lên. Cần gọi thợ đến kiểm tra.
2. Không. Để tắt và gọi đơn vị lắp đặt: lỗi này cho thấy có mối nối DC bị lỏng hoặc đang cháy.
3. Chỉ có đường truyền dữ liệu giám sát (wifi hoặc dongle) bị rớt; bản thân hệ thống vẫn đang chạy.
</details>
