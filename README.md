# AI EDITOR

Ứng dụng chỉnh sửa văn bản và hình ảnh đơn giản, chạy trên web và cài được lên iPhone bằng Safari → Chia sẻ → Thêm vào Màn hình chính.

## Tính năng hiện có
- Soạn văn bản, định dạng và tự lưu trên trình duyệt; mở / xuất TXT; In / Lưu PDF qua chức năng in của trình duyệt.
- Mở ảnh, xoay, cắt, chèn chữ, điều chỉnh độ sáng/tương phản, hoàn tác, xuất PNG/JPG.
- PWA có manifest, service worker và biểu tượng. Không đăng nhập, không API trả phí.

## Giới hạn
- Chưa có tính năng AI, OCR, chỉnh sửa đối tượng chữ có sẵn trong ảnh, chỉnh sửa trực tiếp PDF/Word hoặc layer. Ảnh cần xuất trước khi đóng trang; lưu văn bản chỉ trên thiết bị hiện tại.
- Đây là PWA, chưa phải ứng dụng iOS phát hành qua App Store.

## Chạy
`npm start` rồi truy cập http://localhost:3000. Railway chạy bằng Node và biến PORT của nền tảng.
