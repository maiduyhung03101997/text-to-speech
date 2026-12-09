# Đọc to – Văn bản & PDF thành giọng nói

Công cụ chuyển văn bản hoặc file PDF thành giọng nói, gồm hai phần:

| Thư mục | Mô tả |
|---|---|
| `web/` | Ứng dụng web một file (`index.html`): dán văn bản hoặc tải PDF, chọn giọng nam/nữ, tốc độ, cao độ, rồi nghe trực tiếp. Dùng Web Speech API của trình duyệt. |
| `cli/` | Script Python `doc_sang_mp3.py`: chuyển văn bản/PDF thành file **MP3** (giọng HoaiMy – nữ, NamMinh – nam) bằng `edge-tts`. |

## Ứng dụng web

Mở `web/index.html` trong trình duyệt, hoặc bật **GitHub Pages**:
Settings → Pages → Source: *Deploy from a branch* → Branch `main`, thư mục `/web` (hoặc `/root` nếu chuyển `index.html` ra ngoài).

Lưu ý:
- Giọng đọc do trình duyệt/thiết bị cung cấp; có giọng tiếng Việt hay không phụ thuộc vào máy.
- Nút "Giọng nam/nữ" tự chọn giọng phù hợp nếu có, nếu không sẽ điều chỉnh cao độ.
- PDF được xử lý ngay trên máy bằng [pdf.js](https://mozilla.github.io/pdf.js/) (tải từ cdnjs). PDF dạng ảnh quét cần OCR trước.
- Trang web không xuất được file âm thanh; dùng script ở `cli/` cho việc đó.

## Script xuất MP3

```bash
cd cli
pip install -r requirements.txt
python doc_sang_mp3.py tailieu.pdf                    # giọng nữ → tailieu.mp3
python doc_sang_mp3.py tailieu.pdf --giong nam        # giọng nam
python doc_sang_mp3.py ghichu.txt --toc 1.2 -o out.mp3
python doc_sang_mp3.py --van-ban "Xin chào các bạn" -o chao.mp3
```

Cần kết nối Internet khi chạy (`edge-tts` gọi dịch vụ giọng đọc của Microsoft Edge, không chính thức).

## Đẩy lên GitHub

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/<ten-ban>/doc-to-speech.git
git push -u origin main
```

## Giấy phép

MIT
