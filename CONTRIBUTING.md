# Đóng góp

Chọn một việc nhỏ như sửa đơn vị, làm rõ lời giải, sửa liên kết sách, hoặc cải thiện thao tác bàn phím.

## Báo lỗi

[Mở issue](https://github.com/Ngkh0i/on-thi-qtsh/issues/new) và gửi URL hoặc mã mục, các bước tái hiện, kết quả hiện tại và kết quả mong đợi. Với lỗi trên điện thoại hoặc khi dùng bàn phím, ghi trình duyệt, thiết bị và thao tác bị vướng. Với lỗi chuyên môn, ghi công thức hoặc đáp án đang dùng và nguồn đối chiếu.

## Gửi bản sửa

Tạo nhánh cho thay đổi và giữ mỗi pull request tập trung vào một vấn đề. Nêu trang đã sửa, cách kiểm tra và tác động tới người học. Với ảnh, bảng, bài tập hay mã lấy từ bên ngoài, kèm tác giả, nguồn, phiên bản và điều khoản sử dụng. Dùng [hồ sơ nguồn](docs/provenance.md) để ghi mục mới nếu có.

## Kiểm tra trên máy

Từ thư mục gốc, chạy `python scripts/check_site.py`, rồi chạy `python -m http.server --bind 127.0.0.1 8000` và mở <http://127.0.0.1:8000/>.

- Từ trang chủ, mở một chương Truyền nhiệt và một chương Truyền khối. Mở một đường dẫn có dạng `index.html#N1/ly-thuyet` và tải lại để kiểm tra điều hướng.
- Thử tìm dạng bài, mở lời giải và kiểm tra một lần lưu tiến độ. Kiểm tra trạng thái ở màn hình hẹp.
- Mở trang tra cứu, một liên kết tới PDF và chỉ mục phiên bản cũ. Nếu sửa nội dung có bản in, đối chiếu cả bản web lẫn PDF trước khi phát hành.
- Dùng Tab và Enter ở màn hình rộng và hẹp. Kiểm tra thấy điểm lấy nét, có thể đến vùng nội dung chính, và nội dung chính co vừa màn hình.
- Mở công cụ dành cho nhà phát triển để kiểm tra lỗi JavaScript và tài nguyên tải thất bại trên các trang đã sửa.

English-speaking contributors can file an issue or pull request in English. Include the affected URL, reproduction steps, and any source needed to verify a content correction.
