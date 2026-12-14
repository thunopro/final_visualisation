# Kịch bản thuyết trình (khoảng 11 phút, 20 slide)

Mạch: vì sao hỏi → 3 câu hỏi → dữ liệu và kiểm tra → khám phá → phương pháp và ví dụ → RQ1, RQ2, RQ3 → bảng tổng kết → giới hạn.
Đọc tiêu đề (là câu kết luận) trước, rồi chỉ vào hình để chứng minh.

| # | Slide | Thời gian | Nói gì (gợi ý) |
|---|---|---|---|
| 1 | Tiêu đề | 0:15 | "Em là Thụ, đề tài là arXiv trước và sau ChatGPT." |
| 2 | Why this question | 0:40 | "Sau ChatGPT, các từ như *delve* xuất hiện nhiều hơn hẳn trong abstract, nghĩa là cách viết đã đổi. Nhưng chưa ai xem số lượng bài, lĩnh vực và quy mô nhóm có đổi không." |
| 3 | Three questions | 0:25 | Đọc 3 câu hỏi. |
| 4 | Our data | 0:30 | "Toàn bộ arXiv, 3,2 triệu bài; mỗi bài có ngày nộp, chuyên mục, danh sách tác giả, như bài này." |
| 5 | Cleaning | 0:35 | "Bỏ trùng, bỏ bài bị rút, giữ 12/2016–9/2026, còn khoảng 2 triệu bài. Em so số bài theo năm với thống kê chính thức của arXiv: năm nào cũng lệch dưới 0,3%, nên dữ liệu đủ tin cậy để đếm." |
| 6 | First look | 0:40 | "Bức tranh chung: số bài mỗi năm tăng đều, từ 124 nghìn năm 2017 lên 284 nghìn năm 2025. CS và vật lý mỗi ngành khoảng một phần ba; chủ đề AI chiếm khoảng một phần tư và 5% bài nhắc tới LLM. Phần lớn bài có 2 đến 9 tác giả, nhưng có bài tới 3.435 tác giả." |
| 7 | Months | 0:25 | "Theo tháng: tháng 1 thấp nhất vì nghỉ lễ, tháng 8 thấp vì nghỉ hè, tháng 10 cao nhất vì trùng hạn nộp hội nghị." |
| 8 | Four lessons | 0:45 | "Dữ liệu dạy em bốn điều về cách so sánh. Một: tháng 1 ít hơn tháng trung bình khoảng 15%, tháng 10 nhiều hơn 14%, nên em chỉ so cùng các tháng. Hai: arXiv đã tăng nhanh từ trước ChatGPT, nên em xem thêm giai đoạn sớm hơn để biết sau ChatGPT có nhanh hơn không. Ba: ngành nào cũng tăng số bài, nên em so tỉ trọng chứ không so số bài. Bốn: vài bài có hơn 3.000 tác giả kéo trung bình lên, nên em chia bài theo quy mô nhóm thay vì dùng trung bình." |
| 9 | Method | 0:35 | "Kỹ thuật Family D, phân tích chuỗi thời gian mô tả. Em chia thành ba giai đoạn 3 năm bằng nhau quanh ChatGPT: Earlier, Before, After; năm 2026 chỉ để tham khảo. Mỗi giai đoạn đều từ tháng 12 đến tháng 11 nên có cùng các tháng." |
| 10 | Four steps | 0:45 | "Bốn bước: mỗi bài em ghi tháng nộp, ngành, số tác giả; mỗi tháng em đếm số bài và tỉ lệ từng nhóm; mỗi giai đoạn em lấy trung bình các tháng; cuối cùng so sánh. Before với After cho thấy thay đổi quanh ChatGPT, Earlier với Before cho thấy xu hướng cũ. Thay đổi chỉ là mới nếu lớn hơn xu hướng cũ. Kiểm định Mann–Whitney so các tháng của hai giai đoạn để chắc chênh lệch không phải ngẫu nhiên. Ví dụ, bài 2511.14688 nộp tháng 11/2025, ngành CS, 3 tác giả, sẽ được đếm vào tháng 11/2025 của giai đoạn After." |
| 11 | RQ1 periods | 0:30 | "Mỗi giai đoạn 3 năm nhiều hơn giai đoạn trước khoảng một phần ba, kể cả trước ChatGPT." |
| 12 | RQ1 yearly | 0:45 | "Ba năm đầu sau ChatGPT, arXiv chỉ tăng đúng nhịp cũ, khoảng 15% mỗi năm, sau hai năm 2021–22 gần như đứng yên. Nhưng 9 tháng đầu năm 2026 đã nhiều hơn cùng kỳ 2025 gần một phần ba, tức nhanh gấp đôi. Đây mới là dấu hiệu sớm vì năm chưa hết." |
| 13 | Field mix | 0:30 | "Khoa học máy tính từ khoảng 1/5 lên gần một nửa, nhưng xu hướng này có từ trước ChatGPT." |
| 14 | AI topics | 0:30 | "Tách riêng chủ đề AI: từ 1/10 arXiv lên 1/3." |
| 15 | LLM mentions | 0:35 | "Sau ChatGPT, bài CS nhắc tới mô hình ngôn ngữ lớn tăng vọt, giờ khoảng 1 trong 4 bài. Trả lời RQ2." |
| 16 | Team size | 0:25 | "Từ 2023, nhóm 4–9 tác giả phổ biến nhất." |
| 17 | Solo and big teams | 0:40 | "Bài CS có từ 10 tác giả tăng từ 3% (2022) lên 8% (2026). Nhưng 2026 bài một tác giả tăng lại ở mọi ngành. Trả lời RQ3." |
| 18 | Answers table | 0:40 | Đọc theo hàng: earlier, before, after, 2026. "Các thay đổi năm 2026 mới là tín hiệu." |
| 19 | Limits | 0:30 | "Đây là thay đổi của arXiv, không chứng minh ChatGPT gây ra; arXiv chỉ chiếm khoảng 7% số bài khoa học thế giới, nên kết quả chưa chắc đúng cho mọi ngành khoa học." |
| 20 | Thank you | 0:05 | "Em cảm ơn thầy cô đã lắng nghe, em xin nhận câu hỏi." |

Tổng khoảng 11 phút.

## Câu hỏi có thể gặp

**Q: Làm sao biết thay đổi là do ChatGPT?**
Không khẳng định được. Thiết kế nghiên cứu là mô tả. Cùng giai đoạn còn có các sự kiện khác: phục hồi sau COVID, tài trợ cho AI tăng, chính sách kiểm duyệt của arXiv thay đổi. Đề tài chỉ ra *khi nào* và *ở đâu* thay đổi diễn ra.

**Q: Vì sao chọn giai đoạn 3 năm, từ tháng 12 đến tháng 11?**
Hai giai đoạn dài bằng nhau và gồm cùng các tháng, nên ảnh hưởng mùa vụ (tháng 1 thấp, tháng 10 cao) triệt tiêu. Giai đoạn "sau" bắt đầu ngay tháng sau khi ChatGPT ra mắt.

**Q: Vì sao dùng Mann–Whitney mà không dùng t-test?**
Số tác giả lệch phải rất mạnh (skewness khoảng 36), và 36 giá trị theo tháng không chắc có phân phối chuẩn. Mann–Whitney dựa trên thứ hạng, nên không cần giả định phân phối chuẩn.

**Q: p-value gần 0 thì có ý nghĩa gì?**
Với hơn 500 nghìn bài mỗi giai đoạn, gần như mọi chênh lệch đều có ý nghĩa thống kê. Vì vậy đề tài đọc độ lớn của thay đổi (pp, %), không chỉ đọc p.

**Q: arXiv có đại diện cho khoa học thế giới không?**
Không. arXiv chỉ gồm các ngành định lượng, khoảng 6,9% số bài S&E toàn cầu (NSB 2026), nên kết luận chỉ áp dụng cho arXiv.

**Q: Số liệu năm 2026 có đáng tin không?**
Năm 2026 mới có tháng 1 đến tháng 9. Tháng 10 bị loại vì chưa đủ tháng. Đây là dấu hiệu sớm và cần dữ liệu đủ năm để khẳng định.

**Q: Tại sao lĩnh vực lấy theo primary category?**
Primary category là mã đầu tiên trong cột `categories`, do tác giả chọn làm chuyên mục chính. Các mã còn lại không được dùng.

**Q: Vì sao năm 2026 tăng gần một phần ba, có chắc không?**
Em so tháng 1–9/2026 với tháng 1–9/2025, cùng các tháng nên không bị lệch mùa vụ: tăng khoảng 30%, gấp đôi nhịp 12–16% của các năm trước. Nhưng năm chưa hết, và có thể có lý do khác (arXiv thay đổi chính sách, nhiều hội nghị AI hơn), nên em chỉ gọi là dấu hiệu sớm.

**Q: Kỹ thuật của em giải quyết vấn đề gì?**
Câu hỏi là "có gì thay đổi theo thời gian quanh một mốc không". Phân tích chuỗi thời gian mô tả trả lời đúng câu đó: đếm theo tháng, so các giai đoạn bằng nhau, và dùng giai đoạn sớm hơn làm mốc để tách thay đổi mới khỏi xu hướng cũ. Nó cần dữ liệu có ngày, ngành và số tác giả cho từng bài, đúng là những cột arXiv có.

**Q: Vì sao không dùng ARIMA hay mô hình dự báo?**
Đề tài chỉ cần mô tả và so sánh, không cần dự báo. Cách so các giai đoạn dễ giải thích cho người mới và đủ để trả lời ba câu hỏi. Đây cũng là hướng mở rộng nếu có thêm thời gian.

**Q: Dữ liệu có đáng tin không?**
Số bài theo năm trong dữ liệu khớp số chính thức của arXiv, năm nào cũng lệch dưới 0,3% (slide 5; biểu đồ kiểm tra có trong bài báo).
