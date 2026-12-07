# Lộ trình và phát hành

## Việc ưu tiên

1. Rà bài tập chuyển thể theo mã và xác định phạm vi cấp phép của mã giao diện. Xem [hồ sơ nguồn](provenance.md).
2. Ghi lại cách tạo bản in và đóng gói để người duy trì có thể tái lập từ một commit đã biết. Giữ định dạng URL và dữ liệu tiến độ hiện dùng khi dần tách mã giao diện khỏi dữ liệu.
3. Tiếp tục kiểm tra điều hướng theo liên kết sâu, bàn phím ở phần bài tập, và khả năng đọc bảng hoặc hình trên màn hình hẹp.
4. Thu thập phản hồi tự nguyện về khả năng tìm dạng bài và theo dõi lời giải. Báo cáo tổng hợp và ghi khoảng thời gian thu thập.

## GitHub Pages

Trang tĩnh phục vụ từ thư mục gốc trên `main` với `.nojekyll`. Trang chính và sổ học dùng chung các liên kết theo mã chương và mục. Kiểm tra cả liên kết tĩnh tới PDF và liên kết có dấu `#` do JavaScript xử lý.

## Bản phát hành kế tiếp

Bản web và PDF hiện mang số **v019**. GitHub Releases hiện có [v018](https://github.com/Ngkh0i/on-thi-qtsh/releases/tag/v018) và các bản trước. Trang Phiên bản cũ dẫn tới bản web v019 và ZIP của các bản đã phát hành.

Ghi chú dự thảo cho **Bộ ôn QTSH 2–3 · v019**.

> Ấn bản web v019 của bộ ôn Truyền nhiệt và Truyền khối điều chỉnh nền giấy và viền trang. Sổ học, bài luyện, bảng tra và bản in có tại [trang ôn tập](https://ngkh0i.github.io/on-thi-qtsh/).

Khi phát hành, chọn commit đã kiểm tra, khớp số phiên bản giữa HTML, PDF và chỉ mục, chạy các bước trong [hướng dẫn đóng góp](../CONTRIBUTING.md), và thử mở gói trên một thư mục sạch. Kiểm tra quyền đối với cả PDF/ZIP đính kèm lẫn gói mã nguồn GitHub tự tạo theo thẻ.
