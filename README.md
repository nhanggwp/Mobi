# Mobi – Ôn thi CO3043

Trang web ôn trắc nghiệm môn Phát triển Ứng dụng trên Thiết bị Di động: 347 câu hỏi từ 6 đề thi cũ, chia theo 8 chương, mỗi đáp án đều có giải thích.

**Mở trang:** https://nhanggwp.github.io/Mobi/

- `site/` – trang web (HTML tĩnh). Câu hỏi và giải thích nằm trong `site/questions.json`.
- `scripts/figs.py` – vẽ hình minh họa cho các câu UI (`site/img/ui/`) và gắn vào câu hỏi. Hình này tự vẽ, không có trong đề.
- `scripts/check.py` – kiểm tra dữ liệu câu hỏi.
- `.github/workflows/pages.yml` – mỗi lần push lên `main` sẽ tự kiểm tra và đăng trang.

Chạy thử trên máy:

```bash
python3 -m http.server 8000 --directory site
```

Câu có nhãn **Ngoài slide** là chủ đề không có trong slide 8 chương. Câu có nhãn **Đáp án suy ra** chỉ có ở đề HK231, đề này không có key gốc.
