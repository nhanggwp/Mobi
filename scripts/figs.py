"""Draw the UI illustrations (site/img/ui/*.svg) and link them in questions.json."""
import json
import pathlib
from html import escape

SITE = pathlib.Path(__file__).resolve().parent.parent / "site"
OUT = SITE / "img" / "ui"
INK, MUT, LINE, FILL, PRI, SOFT, OK, NO = (
    "#1c2430", "#5d6878", "#b9c2ce", "#e6eaf0", "#1f5fa8", "#dbe8f7", "#17703f", "#b3261e")
FIGS = {}


def r(x, y, w, h, f=FILL, s="none", rx=4, sw=1.5, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{s}" stroke-width="{sw}" {extra}/>'


def c(x, y, rad, f=FILL, s="none", sw=1.5):
    return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'


def t(x, y, s, size=13, f=INK, a="middle", b=False, mono=False):
    fam = ' font-family="Menlo,Consolas,monospace"' if mono else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{f}" text-anchor="{a}"'
            f'{" font-weight=\"700\"" if b else ""}{fam}>{escape(s)}</text>')


def ln(x1, y1, x2, y2, s=INK, sw=1.5, arrow=False, dash=False):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{s}" stroke-width="{sw}"'
            f'{" marker-end=\"url(#a)\"" if arrow else ""}{" stroke-dasharray=\"4 3\"" if dash else ""}/>')


def path(d, s=INK, f="none", sw=2, arrow=False):
    return (f'<path d="{d}" stroke="{s}" fill="{f}" stroke-width="{sw}" stroke-linecap="round" '
            f'stroke-linejoin="round"{" marker-end=\"url(#a)\"" if arrow else ""}/>')


def phone(x, y=10, w=104, h=180, label=None, col=INK, f="#fff"):
    s = r(x, y, w, h, f, INK, 12, 2) + r(x + w / 2 - 12, y + 5, 24, 3, LINE, rx=1.5)
    return s + (t(x + w / 2, y + h + 20, label, 13, col, b=True) if label else "")


def btn(x, y, w, s, f=PRI, col="#fff", h=20, size=11):
    return r(x, y, w, h, f, rx=5) + t(x + w / 2, y + h / 2 + size * .36, s, size, col, b=True)


def lines(x, y, w, n, gap=10, f=LINE):
    return "".join(r(x, y + i * gap, w if i < n - 1 or n == 1 else w * .6, 4, f, rx=2) for i in range(n))


def keys(x, y, w, rows=3, last=None):
    s = r(x, y, w, rows * 13 + 18, "#cfd6df", rx=0)
    k = (w - 4) / 8
    for j in range(rows):
        s += "".join(r(x + 3 + i * k, y + 4 + j * 13, k - 2, 10, "#fff", rx=2) for i in range(8))
    return s + (last or r(x + 20, y + 4 + rows * 13, w - 40, 10, "#fff", rx=2))


def pic(x, y, w, h):
    return (r(x, y, w, h, SOFT, rx=3) + c(x + w * .75, y + h * .3, h * .11, "#f0b44c")
            + path(f"M{x+3} {y+h-3}L{x+w*.35} {y+h*.4}L{x+w*.6} {y+h*.75}L{x+w*.72} {y+h*.6}L{x+w-3} {y+h-3}Z", "none", "#7ba6d6"))


def tick(x, y, s=OK):
    return path(f"M{x-5} {y}L{x-1} {y+5}L{x+7} {y-6}", s, sw=2.5)


def cross(x, y):
    return path(f"M{x-5} {y-5}L{x+5} {y+5}M{x+5} {y-5}L{x-5} {y+5}", NO, sw=2.5)


def fig(name, nums, cap, body, h=222):
    FIGS[name] = (nums, cap, body, h)


# ---------- design process ----------
wire = phone(12, label="Wireframe") + r(22, 32, 84, 44, "#fff", MUT, 2) + ln(22, 32, 106, 76, MUT) + ln(106, 32, 22, 76, MUT) + lines(22, 88, 84, 3) + r(22, 130, 84, 20, "#fff", MUT, 2) + t(64, 144, "Nút", 11, MUT)
mock = phone(148, label="Mockup") + pic(158, 32, 84, 44) + t(158, 96, "Áo thun", 12, a="start", b=True) + t(158, 112, "199.000đ", 11, NO, "start") + btn(158, 130, 84, "Mua ngay")
proto = phone(284, label="Prototype") + pic(294, 32, 84, 44) + t(294, 96, "Áo thun", 12, a="start", b=True) + t(294, 112, "199.000đ", 11, NO, "start") + btn(294, 130, 84, "Mua ngay") + c(336, 142, 12, "rgba(240,180,76,.55)", "#8a5300") + path("M349 148C366 160 372 168 388 168", "#8a5300", arrow=True)
fig("levels", [60, 63, 65, 73, 74, 80, 82, 85, 87, 92],
    "Wireframe là khung trắng đen, mockup có màu và nội dung như thật, prototype bấm được và chuyển màn hình.",
    wire + mock + proto + t(64, 228, "khung, bố cục", 11, MUT) + t(200, 228, "màu, hình như thật", 11, MUT) + t(336, 228, "bấm, chuyển màn", 11, MUT), 240)

b = ""
for i, (n, v, d) in enumerate([("Research", "Tìm", "khảo sát"), ("Empathize", "Hiểu", "persona"), ("Create", "Vẽ", ""), ("Test", "Thử", "người dùng thử")]):
    x = 6 + i * 99
    on = n == "Create"
    b += r(x, 20, 84, 54, PRI if on else SOFT, PRI, 8) + t(x + 42, 43, n, 13, "#fff" if on else INK, b=True) + t(x + 42, 62, v, 12, "#fff" if on else MUT)
    if d:
        b += t(x + 42, 92, d, 11, MUT)
    if i < 3:
        b += ln(x + 85, 47, x + 94, 47, arrow=True)
b += ln(246, 76, 246, 104, PRI, arrow=True) + r(116, 110, 274, 42, "#fff", PRI, 8) + t(253, 136, "Wireframe · Mockup · Prototype", 14, PRI, b=True)
fig("process", [72, 81, 86, 94], "Wireframe, mockup và prototype đều được làm ở bước Create. Research là bước tìm hiểu người dùng.", b, 168)

b = r(10, 14, 110, 150, "#fffbe9", "#d9c27a", 3) + path("M28 34q30 -4 74 1l1 112q-38 3 -76 -1z", INK) + path("M38 50q26 3 54 0M38 62q20 -3 40 1M38 84q28 -2 54 1v20q-30 3 -54 0zM38 124q26 3 54 -1v14q-28 2 -54 0z", INK)
b += r(136, 22, 110, 150, "#fffbe9", "#d9c27a", 3) + path("M154 42q30 -4 74 1l1 112q-38 3 -76 -1z") + path("M164 56h22v22h-22zM194 56h24v22h-24zM164 88h22v22h-22zM194 88h24v22h-24zM164 124q26 3 54 -1") + r(262, 14, 110, 150, "#fffbe9", "#d9c27a", 3) + path("M280 34q30 -4 74 1l1 112q-38 3 -76 -1z") + c(317, 64, 14, "none", INK, 2) + path("M290 94q26 3 54 0M290 106q26 -3 54 1M290 122h54v14h-54z")
fig("sketch", [78], "Vẽ tay vài phương án trên giấy chỉ mất ít phút nên so sánh và đổi ý rất nhanh.",
    b + t(65, 192, "Cách 1", b=True) + t(191, 192, "Cách 2", b=True) + t(317, 192, "Cách 3", b=True), 205)

b = r(8, 10, 120, 168, "#fff", INK, 8) + c(68, 46, 20, SOFT, PRI) + c(68, 41, 7, PRI) + path("M56 59q12 -14 24 0", PRI, PRI) + t(68, 84, "Lan, 20 tuổi", 12, b=True) + t(18, 106, "Sinh viên", 11, MUT, "start") + t(18, 124, "Muốn: ghi chi", 11, MUT, "start") + t(18, 139, "tiêu thật nhanh", 11, MUT, "start") + t(18, 160, "Ngại: form dài", 11, MUT, "start") + t(68, 198, "User Persona", 13, PRI, b=True)
b += r(140, 10, 120, 168, "#fff8d9", "#d9c27a", 4) + "".join(t(152, 42 + i * 22, s, 12, a="start") for i, s in enumerate(["Là sinh viên,", "tôi muốn ghi", "chi tiêu nhanh", "để không bị", "tiêu quá tay."])) + t(200, 198, "User Story", 13, PRI, b=True)
b += r(272, 10, 120, 168, "#fff", INK, 8) + "".join(c(290, 36 + i * 38, 9, PRI) + t(290, 40 + i * 38, str(i + 1), 11, "#fff", b=True) + t(306, 40 + i * 38, s, 12, a="start") + (ln(290, 46 + i * 38, 290, 62 + i * 38) if i < 3 else "") for i, s in enumerate(["Mở app", "Bấm Thêm", "Nhập tiền", "Lưu"])) + t(332, 198, "User Journey", 13, PRI, b=True)
fig("persona", [66, 76, 79], "Persona là hồ sơ người dùng mẫu, user story là nhu cầu viết ngắn gọn, user journey là các bước họ đi qua.", b, 212)

b = ln(20, 100, 385, 100, LINE, dash=True) + path("M45 60C80 50 100 140 135 145S190 120 225 70S300 40 355 34", PRI, sw=3)
for x, y, s, m in [(45, 60, "Mở app", 1), (135, 145, "Đăng ký dài", -1), (225, 70, "Tìm thấy món", 1), (355, 34, "Nhận hàng", 1)]:
    col = OK if m > 0 else NO
    b += c(x, y, 14, "#fff", col, 2.5) + c(x - 5, y - 3, 1.8, col) + c(x + 5, y - 3, 1.8, col) + path(f"M{x-6} {y+(4 if m>0 else 8)}q6 {6*m} 12 0", col) + t(x, 186, s, 12)
fig("journey", [83], "Experience map vẽ cảm xúc của người dùng lên xuống qua từng bước, nhờ đó biết chỗ nào làm họ khó chịu.", b + t(12, 22, "vui", 12, OK, "start") + t(12, 166, "bực", 12, NO, "start"), 200)

b = r(120, 8, 160, 70, SOFT, PRI, 8) + t(200, 28, "Library", 14, PRI, b=True) + btn(150, 42, 100, "Button") + t(302, 56, "component gốc", 11, MUT, "start") + ln(298, 52, 256, 52, MUT)
for i in range(3):
    x = 20 + i * 130
    b += r(x, 120, 100, 64, "#fff", INK, 6) + lines(x + 12, 132, 76, 2) + btn(x + 20, 156, 60, "Button") + t(x + 50, 204, f"Dự án {i+1}", 12, b=True) + ln(200, 80, x + 50, 114, PRI, arrow=True)
fig("library", [61, 68], "Component là món dùng lại được (ví dụ nút bấm). Library là nơi gom và chia sẻ component cho nhiều dự án.", b, 216)

b = ""
for i, (n, v, e, col) in enumerate([("Strengths", "Điểm mạnh", "dễ dùng", "#dff1e6"), ("Weaknesses", "Điểm yếu", "thiếu kinh nghiệm", "#fbe3e1"), ("Opportunities", "Cơ hội", "ít đối thủ", "#dbe8f7"), ("Threats", "Thách thức", "luật thay đổi", "#fff0d6")]):
    x, y = 62 + (i % 2) * 168, 28 + (i // 2) * 84
    b += r(x, y, 162, 78, col, rx=6) + t(x + 81, y + 26, n, 15, b=True) + t(x + 81, y + 45, v, 12) + t(x + 81, y + 63, "vd: " + e, 11, MUT)
b += t(143, 18, "Có lợi", 12, OK, b=True) + t(311, 18, "Có hại", 12, NO, b=True) + t(30, 64, "Bên", 12, MUT) + t(30, 79, "trong", 12, MUT) + t(30, 148, "Bên", 12, MUT) + t(30, 163, "ngoài", 12, MUT)
fig("swot", [62, 70, 71, 84, 93], "S và W là chuyện bên trong của mình, O và T đến từ bên ngoài.", b, 200)

b = phone(30, label="UI: nhìn thấy") + pic(40, 32, 84, 44) + lines(40, 88, 84, 2) + btn(40, 116, 40, "Mua") + c(106, 126, 9, "#f0b44c") + t(82, 178, "màu, nút, chữ", 11, MUT)
b += r(190, 20, 190, 160, SOFT, rx=10) + "".join(tick(212, 50 + i * 34) + t(230, 54 + i * 34, s, 13, a="start") for i, s in enumerate(["Dễ tìm món cần mua", "Thanh toán nhanh", "Lỗi có chỉ cách sửa", "Dùng xong thấy ổn"])) + t(285, 210, "UX: cảm nhận khi dùng", 13, b=True)
fig("uiux", [69, 91], "UI (User Interface) là phần nhìn thấy và bấm vào. UX (User Experience) là trải nghiệm khi dùng.", b)

# ---------- flows ----------
b = ""
for i, (n, act) in enumerate([("1. Giỏ hàng", "Tiếp"), ("2. Địa chỉ", "Tiếp"), ("3. Thanh toán", "Đặt")]):
    x = 12 + i * 136
    b += phone(x, label=n) + "".join(r(x + 14 + k * 27, 28, 22, 4, PRI if k <= i else LINE, rx=2) for k in range(3)) + btn(x + 10, 156, 84, act)
    if i == 0:
        b += "".join(pic(x + 10, 44 + k * 32, 26, 24) + lines(x + 42, 50 + k * 32, 48, 2) for k in range(3))
    elif i == 1:
        b += "".join(t(x + 10, 54 + k * 32, s, 10, MUT, "start") + r(x + 10, 58 + k * 32, 84, 16, "#fff", LINE) for k, s in enumerate(["Đường", "Quận", "Điện thoại"]))
    else:
        b += "".join(c(x + 18, 56 + k * 28, 6, "#fff", PRI, 2) + (c(x + 18, 56 + k * 28, 3, PRI) if k == 0 else "") + t(x + 30, 60 + k * 28, s, 11, a="start") for k, s in enumerate(["Thẻ", "Ví", "Tiền mặt"]))
    if i < 2:
        b += ln(x + 107, 100, x + 130, 100, PRI, 2, True)
fig("steps", [64, 131, 141, 161, 163], "Việc dài được chia thành vài màn hình, mỗi màn chỉ làm một việc nên ít nhầm.", b)

b = phone(70, label="Dùng ngay") + t(122, 42, "Khám phá", 12, b=True) + "".join(pic(80 + (k % 2) * 44, 52 + (k // 2) * 40, 40, 34) for k in range(4)) + btn(80, 150, 84, "Để sau", FILL, INK, size=11) + phone(226, label="Cần thì mới hỏi") + t(278, 42, "Đặt hàng", 12, b=True) + lines(236, 56, 84, 2) + r(236, 84, 84, 80, SOFT, PRI, 6) + t(278, 104, "Đăng nhập để", 10) + t(278, 117, "đặt hàng", 10) + btn(246, 132, 64, "Đăng nhập", size=10) + ln(180, 100, 218, 100, PRI, 2, True)
fig("guest", [129, 144], "Cho xem trước không cần đăng nhập, chỉ hỏi khi tính năng thật sự cần tài khoản.", b)

b = ""
for i, (s1, s2) in enumerate([("Ghi chi tiêu", "chỉ 2 chạm"), ("Đặt giới hạn", "khỏi tiêu lố"), ("Xem báo cáo", "theo tháng")]):
    x = 12 + i * 136
    b += phone(x) + c(x + 52, 70, 26, SOFT, PRI) + [path(f"M{x+52} 58v24M{x+40} 70h24", PRI, sw=3), path(f"M{x+38} 80a15 15 0 1 1 28 0M{x+52} 78l8 -12", PRI, sw=3), path(f"M{x+42} 82v-10M{x+52} 82v-22M{x+62} 82v-16", PRI, sw=5)][i] + t(x + 52, 118, s1, 12, b=True) + t(x + 52, 134, s2, 11, MUT) + "".join(c(x + 42 + k * 10, 148, 2.5, PRI if k == i else LINE) for k in range(3)) + btn(x + 20, 158, 64, "Bắt đầu" if i == 2 else "Tiếp", size=10)
fig("onboarding", [170], "Vài màn hình giới thiệu ngắn lúc mở app lần đầu giúp người dùng nắm tính năng chính.", b, 200)

# ---------- comparisons ----------
def good_bad(left, right, ll, rl):
    return phone(62, label=ll, col=NO) + left + cross(40, 100) + phone(234, label=rl, col=OK) + right + tick(362, 100)

fig("declutter", [132, 140, 145, 159], "Màn hình nhỏ nên chỉ giữ thông tin chính và ít nút. Phần phụ ẩn đi, bấm vào mới hiện.",
    good_bad("".join(btn(70 + (k % 3) * 30, 26 + (k // 3) * 17, 27, "Nút", "#8794a6", h=14, size=8) for k in range(9)) + lines(70, 82, 88, 6, 7) + "".join(pic(70 + k * 30, 128, 27, 22) for k in range(3)) + "".join(btn(70 + k * 30, 158, 27, "Nút", "#8794a6", h=14, size=8) for k in range(3)),
             pic(244, 32, 84, 56) + t(244, 108, "Trà sữa", 13, a="start", b=True) + t(244, 124, "Xem thêm ›", 10, PRI, "start") + btn(244, 146, 84, "Đặt món"), "Rối", "Gọn"))

f1 = "".join(t(72, 38 + k * 21, s, 8, MUT, "start") + r(72, 40 + k * 21, 84, 10, "#fff", LINE, 2) for k, s in enumerate(["Họ", "Tên", "Giới tính", "Ngày sinh", "Nghề nghiệp", "Email", "Mật khẩu"]))
fig("shortform", [157], "Bỏ các ô không cần khi đăng ký thì người dùng gõ ít hơn và ít bỏ cuộc hơn.",
    good_bad(f1, "".join(t(244, 56 + k * 38, s, 10, MUT, "start") + r(244, 60 + k * 38, 84, 18, "#fff", LINE, 3) for k, s in enumerate(["Email", "Mật khẩu"])) + btn(244, 130, 84, "Đăng ký"), "7 ô phải nhập", "Chỉ 2 ô"))

k1 = t(72, 40, "Họ tên", 9, MUT, "start") + r(72, 44, 84, 16, "#fff", LINE) + t(72, 74, "Email", 9, MUT, "start") + r(72, 78, 84, 16, "#fff", LINE) + t(72, 108, "Mật khẩu", 9, MUT, "start") + r(72, 112, 84, 16, "#fff", NO) + keys(64, 118, 100) + t(114, 142, "che mất ô nhập", 10, NO, b=True)
k2 = r(244, 32, 84, 16, "#fff", LINE) + t(244, 62, "Mật khẩu", 9, MUT, "start") + r(244, 66, 84, 18, "#fff", PRI, 4, 2) + t(250, 79, "••••|", 11, a="start") + path("M286 110V92", OK, sw=2.5, arrow=True) + keys(236, 118, 100)
fig("keyboard", [120], "Khi bàn phím hiện lên, nội dung được đẩy lên để ô đang nhập không bị che.", good_bad(k1, k2, "Bị che", "Đẩy form lên"))

b = phone(40, label="Hamburger menu") + r(46, 24, 92, 160, "rgba(28,36,48,.25)", rx=0) + r(46, 24, 66, 160, "#fff", LINE, 0) + path("M120 34h12M120 39h12M120 44h12", "#fff") + "".join(t(54, 46 + k * 20, s, 11, a="start") for k, s in enumerate(["Hồ sơ", "Ví", "Lịch sử", "Ưu đãi", "Trợ giúp", "Cài đặt"]))
b += phone(256, label="Bottom navigation") + pic(266, 32, 84, 44) + lines(266, 88, 84, 4) + ln(262, 148, 354, 148, LINE) + "".join(c(277 + k * 31, 160, 6, PRI if k == 0 else LINE) + t(277 + k * 31, 178, s, 9, PRI if k == 0 else MUT) for k, s in enumerate(["Nhà", "Tìm", "Tôi"]))
fig("nav", [121], "Hamburger giấu được nhiều mục phụ. Bottom navigation luôn hiện, hợp với 3 đến 5 mục chính cần bấm nhanh.", b + t(92, 226, "nhiều mục phụ", 11, MUT) + t(308, 226, "3–5 mục chính", 11, MUT), 236)

b = phone(40, label="Kết quả tìm") + r(50, 30, 60, 16, "#fff", LINE, 8) + t(56, 42, "áo thun", 10, a="start") + btn(114, 30, 24, "Lọc", h=16, size=9) + "".join(pic(50 + (k % 2) * 44, 54 + (k // 2) * 42, 40, 36) for k in range(6)) + ln(150, 100, 244, 100, PRI, 2, True) + t(197, 90, "bấm Lọc", 11, PRI)
b += phone(256, label="Bottom sheet") + r(262, 24, 92, 160, "rgba(28,36,48,.35)", rx=0) + r(262, 84, 92, 100, "#fff", rx=8) + r(298, 89, 20, 3, LINE) + t(270, 108, "Giá", 11, a="start") + ln(296, 104, 344, 104, LINE, 3) + c(322, 104, 5, PRI) + t(270, 128, "Size", 11, a="start") + "".join(r(298 + k * 16, 118, 13, 13, SOFT if k else PRI, rx=3) for k in range(3)) + btn(270, 148, 76, "Áp dụng")
fig("sheet", [122], "Bộ lọc nằm trong bottom sheet, bấm mới trượt lên nên kết quả vẫn đủ chỗ hiển thị.", b)

b = r(8, 14, 236, 146, FILL, INK, 6, 2) + r(106, 160, 40, 12, INK, rx=0) + r(80, 172, 92, 5, INK, rx=2)
for x, y, w, h in [(18, 24, 120, 84), (96, 56, 110, 78), (150, 22, 86, 60)]:
    b += r(x, y, w, h, "#fff", MUT, 3) + r(x, y, w, 11, SOFT, rx=3) + lines(x + 8, y + 20, w - 16, 4, 9)
b += phone(280, 14, 92, 160) + lines(290, 40, 72, 3) + pic(290, 74, 72, 44) + btn(290, 132, 72, "Nút to", h=26) + t(126, 200, "Máy tính", b=True) + t(326, 200, "Điện thoại", b=True) + t(126, 218, "nhiều cửa sổ, chuột, phím tắt", 11, MUT) + t(326, 218, "một màn hình, chạm", 11, MUT)
fig("desktop", [123, 136, 150, 151, 162], "Máy tính đủ rộng để mở nhiều cửa sổ và có chuột, bàn phím. Điện thoại nhỏ nên thường xem một màn hình mỗi lúc.", b, 230)

b = ""
for x, w, h, n, d in [(14, 70, 124, "Nhỏ", "1 cột"), (112, 92, 164, "Lớn", "1 cột, rộng hơn"), (234, 152, 190, "Tablet", "2 cột")]:
    y = 202 - h
    b += phone(x, y, w, h, n)
    if n == "Tablet":
        b += "".join(pic(x + 12 + (k % 2) * 66, y + 18 + (k // 2) * 54, 60, 46) for k in range(6))
    else:
        b += "".join(pic(x + 10, y + 18 + k * (h - 26) / 3, w - 20, (h - 26) / 3 - 7) for k in range(3))
    b += t(x + w / 2, 238, d, 11, MUT)
fig("responsive", [126, 152], "Cùng một nội dung phải tự co giãn theo kích thước và độ phân giải của từng màn hình.", b, 248)

# ---------- interaction ----------
def finger(x, y):
    return c(x, y, 11, "rgba(240,180,76,.55)", "#8a5300")

b = ""
for i, (n, v) in enumerate([("Tap", "chạm"), ("Swipe", "vuốt"), ("Pinch", "chụm/mở"), ("Long press", "nhấn giữ")]):
    x = 8 + i * 99
    b += r(x, 12, 86, 110, "#fff", INK, 10, 2)
    m = x + 43
    b += [finger(m, 66) + c(m, 66, 20, "none", "#8a5300"),
          finger(m - 22, 66) + path(f"M{m-8} 66h28", "#8a5300", arrow=True),
          finger(m - 10, 76) + finger(m + 10, 56) + path(f"M{m-20} 88l-8 9", "#8a5300", arrow=True) + path(f"M{m+20} 44l8 -9", "#8a5300", arrow=True),
          finger(m, 66) + c(m, 66, 20, "none", "#8a5300") + c(m, 66, 28, "none", "#8a5300", 1) + t(m, 112, "1 giây", 10, MUT)][i]
    b += t(m, 142, n, 13, b=True) + t(m, 158, v, 11, MUT)
fig("gesture", [112, 124, 148, 149, 165], "Trên điện thoại, thao tác chính là cử chỉ ngón tay trên màn hình cảm ứng.", b, 170)

b = phone(60, label="1. Kéo xuống") + finger(112, 52) + path("M112 68v30", "#8a5300", arrow=True) + "".join(r(70, 112 + k * 22, 84, 16, SOFT, rx=3) for k in range(3)) + ln(172, 100, 226, 100, PRI, 2, True) + phone(236, label="2. Nội dung mới") + path("M297 38a9 9 0 1 0 2 8", PRI, sw=3) + r(246, 62, 84, 16, PRI, rx=3) + t(288, 74, "Bài mới", 10, "#fff", b=True) + "".join(r(246, 84 + k * 22, 84, 16, SOFT, rx=3) for k in range(4))
fig("pull", [114, 283], "Pull-to-refresh: kéo danh sách xuống rồi thả, app tải lại nội dung mới.", b)

b = phone(60, label="Phân trang") + "".join(r(70, 30 + k * 24, 84, 18, SOFT, rx=3) for k in range(5)) + "".join(btn(72 + k * 20, 158, 17, s, PRI if k == 1 else FILL, "#fff" if k == 1 else INK, 17, 10) for k, s in enumerate(["1", "2", "3", "›"]))
b += phone(236, label="Cuộn vô hạn") + "".join(r(246, 30 + k * 24, 84, 18, SOFT, rx=3) for k in range(5)) + path("M297 160a8 8 0 1 0 2 7", PRI, sw=2.5) + path("M354 60v84", "#8a5300", arrow=True) + t(112, 226, "chỉ giữ một trang", 11, MUT) + t(288, 226, "danh sách dài dần", 11, MUT)
fig("paging", [168, 275], "Phân trang chỉ tải và giữ một trang nên nhẹ. Cuộn vô hạn tải thêm khi tới cuối, danh sách càng lúc càng dài.", b, 236)

b = phone(60, label="Điện thoại") + keys(62, 128, 100, 3) + r(70, 34, 84, 20, "#fff", PRI, 4) + t(76, 48, "Xin chào|", 11, a="start") + finger(132, 140) + t(112, 226, "chạm, bàn phím ảo", 11, MUT)
b += r(268, 8, 40, 34, "#8794a6", rx=4) + r(268, 150, 40, 34, "#8794a6", rx=4) + r(244, 40, 88, 112, "#fff", INK, 18, 2) + r(332, 78, 8, 24, INK, rx=3) + t(288, 88, "10:09", 22, b=True) + t(288, 112, "♥ 72", 13, NO) + t(288, 210, "Đồng hồ", b=True) + t(288, 226, "nút xoay, giọng nói, chạm ít", 11, MUT)
fig("wearable", [138], "Điện thoại nhập chủ yếu bằng chạm. Đồng hồ màn hình nhỏ nên kết hợp thêm nút xoay và giọng nói.", b, 236)

# ---------- visual ----------
b = t(20, 24, "Bật", 13, a="start", b=True) + btn(20, 36, 160, "Gửi", h=38, size=15) + t(220, 24, "Tắt (disabled)", 13, a="start", b=True) + btn(220, 36, 160, "Gửi", "#d3d8df", "#8a94a2", 38, 15) + t(100, 94, "bấm được", 12, MUT) + t(300, 94, "chưa điền đủ, không bấm được", 11, MUT)
fig("disabled", [113], "Nút bị vô hiệu hóa thường có màu xám để người dùng biết là chưa bấm được.", b, 108)

b = ""
for i, (hx, n, tc) in enumerate([("#FFFFFF", "trắng", INK), ("#000000", "đen", "#fff"), ("#FF0000", "đỏ", "#fff"), ("#00FF00", "xanh lá", INK), ("#0000FF", "xanh dương", "#fff"), ("#00FFFF", "xanh lơ", INK)]):
    x, y = 10 + (i % 3) * 130, 44 + (i // 3) * 74
    b += r(x, y, 120, 62, hx, LINE, 6) + t(x + 60, y + 28, hx, 14, tc, b=True, mono=True) + t(x + 60, y + 47, n, 12, tc)
fig("hex", [115, 125, 128, 137, 143], "Mã #RRGGBB: 2 số đầu là đỏ, 2 số giữa là xanh lá, 2 số cuối là xanh dương. FF là nhiều nhất, 00 là không có.",
    t(140, 28, "#", 20, b=True, mono=True) + t(168, 28, "RR", 20, "#d00000", b=True, mono=True) + t(200, 28, "GG", 20, "#0a7a0a", b=True, mono=True) + t(232, 28, "BB", 20, "#0000d0", b=True, mono=True) + b, 188)

b = ""
for i, (hx, p, o) in enumerate([("#FF0000FF", "100%", 1), ("#FF000080", "50%", .5), ("#FF000033", "20%", .2)]):
    x = 10 + i * 130
    b += "".join(r(x + a * 15, 12 + k * 15, 15, 15, "#c9cfd8" if (a + k) % 2 else "#fff", rx=0) for a in range(8) for k in range(5)) + r(x, 12, 120, 75, "#f00", LINE, 0, 1, f'fill-opacity="{o}"') + t(x + 60, 108, hx, 13, b=True, mono=True) + t(x + 60, 126, "đậm " + p, 12, MUT)
fig("alpha", [127], "Hai số cuối của #RRGGBBAA là kênh alpha, dùng để chỉnh độ trong suốt.", b, 138)

b = phone(62, label="Không phân cấp", col=NO) + lines(72, 40, 84, 10, 12, MUT) + cross(40, 100) + phone(234, label="Có phân cấp", col=OK) + t(244, 52, "Giảm 50%", 16, a="start", b=True) + t(244, 70, "Chỉ hôm nay", 11, MUT, "start") + pic(244, 80, 84, 44) + btn(244, 136, 84, "Mua ngay", h=26, size=12) + tick(362, 100)
fig("hierarchy", [118], "Chữ to, đậm và màu nổi dẫn mắt người dùng tới nội dung quan trọng nhất trước.", b)

icons = [
    ("Tìm kiếm", lambda x, y: c(x - 3, y - 3, 10, "none", INK, 2.5) + path(f"M{x+5} {y+5}l8 8", sw=3)),
    ("Trang chủ", lambda x, y: path(f"M{x-14} {y}L{x} {y-13}L{x+14} {y}M{x-9} {y-3}v15h18v-15", sw=2.5)),
    ("Giỏ hàng", lambda x, y: path(f"M{x-15} {y-11}h6l4 16h14l4 -12h-20", sw=2.5) + c(x - 3, y + 11, 2.5, INK) + c(x + 8, y + 11, 2.5, INK)),
    ("Quay lại", lambda x, y: path(f"M{x+5} {y-12}l-12 12l12 12", sw=3)),
    ("Xóa", lambda x, y: path(f"M{x-11} {y-8}h22M{x-4} {y-8}v-4h8v4M{x-8} {y-8}l2 21h12l2 -21", sw=2.5)),
]
fig("convention", [119], "Ai cũng quen các biểu tượng này, nên dùng đúng quy ước thì khỏi phải học lại.",
    "".join(r(8 + i * 78, 12, 70, 70, SOFT, rx=12) + f(43 + i * 78, 47) + t(43 + i * 78, 102, n, 12) for i, (n, f) in enumerate(icons)), 116)

b = "".join(r(30 + a * 12, 14 + k * 12, 12, 12, INK, rx=0) for k, row in enumerate(["..####....", ".##..##...", "##....##..", "##....##..", ".##..##...", "..####....", ".....###..", "......###.", ".......##."]) for a, ch in enumerate(row) if ch == "#")
b += c(268, 54, 34, "none", INK, 13) + path("M293 80l30 30", sw=14) + t(90, 150, "PNG phóng to", b=True, f=NO) + t(90, 167, "vỡ hình", 12, MUT) + t(290, 150, "Vector phóng to", b=True, f=OK) + t(290, 167, "vẫn nét, một file cho mọi cỡ", 12, MUT)
fig("vector", [167], "Icon vector font chỉ lưu nét vẽ nên nhẹ, phóng to không vỡ. Ảnh JPEG/PNG lưu từng điểm ảnh.", b, 180)

b = phone(40, label="Chữ lớn, tương phản") + t(50, 54, "Số dư", 17, a="start", b=True) + t(50, 78, "500.000đ", 16, a="start", b=True) + btn(50, 104, 84, "Nạp tiền", INK, h=34, size=14) + phone(256, label="Đọc màn hình") + pic(272, 40, 72, 54) + r(268, 36, 80, 62, "none", "#8a5300", 4, 3) + r(264, 112, 88, 48, SOFT, rx=8) + t(308, 132, "“Ảnh: ngọn núi", 10) + t(308, 146, "lúc bình minh”", 10) + path("M232 120q8 12 0 24M222 124q5 8 0 16", "#8a5300", sw=2.5)
fig("a11y", [139], "Chữ lớn, màu tương phản, nút to và nhãn cho trình đọc màn hình giúp người khuyết tật dùng được app.", b)

# ---------- input ----------
def kb(x, label, field, special, value, secure=False):
    s = phone(x, label=label) + t(x + 10, 46, field, 10, MUT, "start") + r(x + 10, 50, 84, 20, "#fff", PRI, 4, 2) + t(x + 15, 64, value, 10, a="start")
    if special == "num":
        return s + r(x + 2, 108, 100, 76, "#cfd6df", rx=0) + "".join(btn(x + 6 + (k % 3) * 31, 112 + (k // 3) * 18, 28, d, "#fff", INK, 15, 10) for k, d in enumerate("123456789 0⌫") if d != " ")
    sp = "".join(btn(x + 6 + off, 168, w, d, "#fff", INK, 12, 9) for off, w, d in special)
    return s + keys(x + 2, 126, 100, 3, sp)

fig("inputs", [134, 164], "Bàn phím ảo đổi theo loại dữ liệu: ô email có sẵn phím @, ô số chỉ hiện các phím số.",
    kb(12, "Văn bản", "Tên", [(0, 92, "cách")], "Lan|") + kb(148, "Email", "Email", [(0, 50, "cách"), (53, 17, "@"), (73, 19, ".")], "lan@|") + kb(284, "Số", "Điện thoại", "num", "0901|"))

b = r(10, 14, 180, 60, "#fff", INK, 6) + t(20, 34, "<TextInput />", 12, PRI, "start", mono=True) + r(20, 42, 160, 22, "#fff", LINE) + t(28, 57, "Nguyễn Lan|", 12, a="start")
b += r(206, 14, 184, 60, "#fff", INK, 6) + t(214, 34, "secureTextEntry={true}", 12, PRI, "start", mono=True) + r(216, 42, 164, 22, "#fff", LINE) + t(224, 58, "••••••••|", 14, a="start") + t(100, 94, "gõ chữ bình thường", 12, MUT) + t(298, 94, "che ký tự (mật khẩu)", 12, MUT)
fig("textinput", [130, 135], "TextInput là ô để gõ chữ. Thêm secureTextEntry={true} thì chữ gõ vào bị che.", b, 108)

b = phone(70, w=140) + t(80, 42, "Địa chỉ giao", 10, MUT, "start") + r(80, 46, 120, 20, "#fff", PRI, 4, 2) + t(85, 60, "268 Lý|", 11, a="start") + r(80, 68, 120, 64, "#fff", LINE, 4) + r(81, 70, 118, 18, SOFT, rx=3) + "".join(t(85, 83 + k * 20, s, 10, a="start") for k, s in enumerate(["268 Lý Thường Kiệt", "268 Lý Tự Trọng", "268 Lý Chính Thắng"])) + keys(72, 138, 136, 2) + ln(246, 79, 204, 79, OK, 2, True) + t(252, 84, "chọn, khỏi gõ hết", 13, OK, "start", True)
fig("suggest", [173], "Địa chỉ vừa dài vừa dễ gõ sai, nên gợi ý để người dùng chọn.", b, 200)

b = phone(148) + t(200, 42, "Thêm chi tiêu", 11, b=True) + t(200, 72, "50.000đ", 18, PRI, b=True) + "".join(btn(156 + k * 30, 86, 27, s, PRI if k == 0 else FILL, "#fff" if k == 0 else INK, 18, 9) for k, s in enumerate(["Ăn", "Xe", "Nhà"])) + t(158, 124, "Gợi ý: cà phê 45k", 9, MUT, "start") + btn(158, 146, 84, "Lưu", h=26, size=13) + t(270, 76, "nhập số", 12, MUT, "start") + t(270, 100, "chọn loại", 12, MUT, "start") + t(270, 164, "xong!", 12, OK, "start", True)
fig("quickadd", [98], "Nhập nhanh trong vài chạm và có gợi ý sẵn thì người dùng mới chịu ghi đều.", b, 200)

b = phone(40, label="Có mạng") + "".join(pic(50, 32 + k * 48, 84, 40) for k in range(3)) + phone(256, label="Mất mạng") + r(258, 24, 100, 18, "#8a5300", rx=0) + t(308, 37, "Không có mạng", 10, "#fff", b=True) + "".join(r(266, 50 + k * 38, 84, 30, FILL, LINE, 3) for k in range(2)) + t(308, 138, "Đang xem bản đã lưu", 8.5, MUT) + btn(276, 150, 64, "Thử lại", size=10)
fig("offline", [133, 146, 166], "Mạng di động hay chập chờn, nên phải thiết kế cả lúc mất mạng: báo rõ, cho xem dữ liệu đã lưu, có nút thử lại.", b)

# ---------- components ----------
cells = [
    ("Button", lambda x, y: btn(x + 22, y + 18, 80, "Lưu", h=26, size=13)),
    ("Check Box", lambda x, y: r(x + 36, y + 20, 20, 20, PRI, rx=4) + tick(x + 45, y + 30, "#fff") + r(x + 68, y + 20, 20, 20, "#fff", MUT, 4, 2)),
    ("Radio Button", lambda x, y: c(x + 46, y + 30, 10, "#fff", PRI, 2.5) + c(x + 46, y + 30, 5, PRI) + c(x + 78, y + 30, 10, "#fff", MUT, 2)),
    ("Toggle", lambda x, y: r(x + 38, y + 18, 48, 26, OK, rx=13) + c(x + 73, y + 31, 10, "#fff")),
    ("Slider", lambda x, y: r(x + 16, y + 28, 92, 5, LINE, rx=2) + r(x + 16, y + 28, 54, 5, PRI, rx=2) + c(x + 70, y + 30, 9, PRI)),
    ("Dropdown", lambda x, y: r(x + 16, y + 17, 92, 26, "#fff", MUT) + t(x + 24, y + 35, "TP.HCM", 12, a="start") + path(f"M{x+90} {y+27}l5 6l5 -6")),
    ("Date Picker", lambda x, y: r(x + 34, y + 10, 56, 42, "#fff", MUT) + r(x + 34, y + 10, 56, 10, PRI) + "".join(r(x + 39 + (k % 5) * 10, y + 25 + (k // 5) * 9, 6, 6, NO if k == 7 else LINE, rx=1) for k in range(15))),
    ("TextInput", lambda x, y: r(x + 16, y + 17, 92, 26, "#fff", PRI, sw=2) + t(x + 24, y + 35, "abc|", 13, a="start")),
    ("ActivityIndicator", lambda x, y: "".join(ln(x + 62 + 8 * dx, y + 30 + 8 * dy, x + 62 + 15 * dx, y + 30 + 15 * dy, f"rgba(31,95,168,{(k+1)/8})", 3.5) for k, (dx, dy) in enumerate([(0, -1), (.71, -.71), (1, 0), (.71, .71), (0, 1), (-.71, .71), (-1, 0), (-.71, -.71)]))),
]
b = "".join(r(6 + (i % 3) * 131, 8 + (i // 3) * 86, 125, 80, "#fff", LINE, 8) + f(6 + (i % 3) * 131, 8 + (i // 3) * 86) + t(68 + (i % 3) * 131, 78 + (i // 3) * 86, n, 12, b=True) for i, (n, f) in enumerate(cells))
fig("controls", [147, 160, 169, 172, 177, 178], "Các thành phần giao diện hay gặp. Check box chọn được nhiều, radio chỉ chọn một, toggle để bật/tắt.", b, 268)

b = r(8, 10, 190, 170, SOFT, PRI, 8, 2) + t(18, 28, "<View>", 12, PRI, "start", True, True) + r(22, 38, 162, 58, "#fff", OK, 6, 2) + t(32, 55, "<View>", 12, OK, "start", True, True) + c(48, 76, 12, "#7ba6d6") + t(70, 81, "Lan, 20 tuổi", 13, a="start") + r(22, 104, 162, 64, "#fff", "#8a5300", 6, 2) + t(32, 121, "<View>", 12, "#8a5300", "start", True, True) + t(32, 146, "Xin chào!", 15, a="start") + t(32, 161, "↑ <Text>", 11, MUT, "start", mono=True)
b += "".join(t(214, 28 + k * 18, s, 12, col, "start", mono=True) for k, (s, col) in enumerate([("<View>", PRI), ("  <View>", OK), ("    <Image/>", INK), ("    <Text/>", INK), ("  </View>", OK), ("  <View>", "#8a5300"), ("    <Text/>", INK), ("  </View>", "#8a5300"), ("</View>", PRI)])).replace("  ", "  ")
fig("view", [142, 153, 155, 174], "View là khối cơ bản để dựng bố cục và lồng nhau được. Chữ phải nằm trong Text.", b, 192)

b = ""
for x, d, s in [(10, "column", "mặc định: xếp dọc"), (206, "row", "xếp ngang")]:
    b += r(x, 12, 184, 130, "#fff", INK, 6, 2) + "".join((r(x + 10, 22 + k * 38, 164, 32, SOFT, PRI) + t(x + 92, 43 + k * 38, str(k + 1), 14, b=True)) if d == "column" else (r(x + 10 + k * 56, 22, 50, 110, SOFT, PRI) + t(x + 35 + k * 56, 82, str(k + 1), 14, b=True)) for k in range(3)) + t(x + 92, 162, f"'{d}'", 13, PRI, b=True, mono=True) + t(x + 92, 179, s, 12, MUT)
fig("flex", [116], "React Native mặc định xếp dọc (column), khác với web mặc định là row.", b, 192)

b = r(14, 14, 100, 100, "#fff", LINE, 0) + pic(14, 14, 100, 100) + t(64, 136, "ảnh gốc", 12, MUT) + ln(128, 64, 170, 64, PRI, 2, True) + '<clipPath id="k"><circle cx="234" cy="64" r="50"/></clipPath><g clip-path="url(#k)">' + pic(184, 14, 100, 100) + "</g>" + c(234, 64, 50, "none", PRI, 2) + t(234, 136, "avatar tròn", 12, MUT) + "".join(t(292, 46 + k * 18, s, 10.5, a="start", mono=True) for k, s in enumerate(["width: 100", "height: 100"])) + t(292, 84, "borderRadius:50", 10.5, PRI, "start", True, True) + t(292, 101, "= width / 2", 10.5, MUT, "start", mono=True)
fig("avatar", [110], "Ảnh vuông có borderRadius bằng nửa chiều rộng (hoặc số rất lớn) thì thành hình tròn.", b, 150)

b = phone(50, label="FlatList") + r(60, 26, 84, 30, PRI, rx=4) + t(102, 45, "Header", 11, "#fff", b=True) + "".join(r(60, 62 + k * 24, 84, 18, SOFT, rx=3) + t(102, 75 + k * 24, f"item {k+1}", 10) for k in range(5)) + ln(236, 41, 152, 41, PRI, 2, True) + t(242, 46, "ListHeaderComponent", 12, PRI, "start", True, True) + t(242, 112, "renderItem", 12, MUT, "start", mono=True) + ln(236, 108, 152, 108, MUT, 1.5, True)
fig("header", [111], "ListHeaderComponent hiện phần tử ở đầu danh sách, phía trên các item.", b)

def longlist(x, label, sub, virtual):
    s = phone(x, 46, 104, 104)
    for k in range(9):
        y = 10 + k * 20
        vis = 52 <= y <= 136
        s += r(x + 10, y, 84, 15, SOFT if vis or not virtual else "none", PRI if vis or not virtual else LINE, 3, 1.5, "" if vis or not virtual else 'stroke-dasharray="3 3"')
    return s + t(x + 52, 208, label, 14, b=True) + t(x + 52, 225, sub, 11, MUT)

fig("scroll", [117, 156], "ScrollView vẽ hết mọi thứ một lần, hợp với form. FlatList chỉ vẽ phần gần màn hình, hợp với danh sách dài.",
    longlist(50, "ScrollView", "vẽ hết tất cả", False) + longlist(246, "FlatList", "chỉ vẽ phần đang thấy", True), 236)

b = phone(148) + r(156, 26, 88, 156, "none", PRI, 4, 2) + lines(164, 36, 72, 2) + r(164, 62, 72, 74, SOFT, "#8a5300", 4, 2) + lines(172, 74, 56, 5) + lines(164, 148, 72, 3) + path("M120 50v90", PRI, sw=2.5, arrow=True) + path("M280 76v42", "#8a5300", sw=2.5, arrow=True) + t(60, 92, "ScrollView ngoài", 12, PRI, b=True) + t(340, 100, "ScrollView trong", 12, "#8a5300", b=True) + t(200, 212, "vuốt ở giữa: cái nào cuộn?", 13, NO, b=True)
fig("nested", [175], "Lồng ScrollView vẫn chạy nhưng tốn hiệu năng và dễ rối thao tác cuộn, nên không khuyến khích.", b)

b = r(8, 12, 232, 124, "#f3f5f8", LINE, 6) + "".join(t(18, 34 + k * 20, s, 12, col, "start", mono=True) for k, (s, col) in enumerate([("<View style={{", INK), ("  backgroundColor:'red',", PRI), ("  width: 80,", PRI), ("  height: 80,", PRI), ("}} />", INK)])) + ln(248, 74, 284, 74, PRI, 2, True) + r(296, 34, 80, 80, "#ff0000", rx=0)
fig("style", [154], "Trong React Native, style là một object JavaScript truyền qua prop style, không dùng file CSS.", b, 148)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    qfile = SITE / "questions.json"
    raw = qfile.read_text(encoding="utf-8")
    qs = json.loads(raw)
    by = {q["n"]: q for q in qs}
    for q in qs:
        q.pop("fig", None)
        q.pop("cap", None)
    for name, (nums, cap, body, h) in FIGS.items():
        (OUT / f"{name}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="{round(h*1.6)}" viewBox="0 0 400 {h}" '
            'font-family="system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif">'
            '<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" '
            f'orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker></defs>'
            f'<rect width="400" height="{h}" fill="#fff"/>{body}</svg>\n', encoding="utf-8")
        for n in nums:
            assert "fig" not in by[n], f"question {n} already has a figure"
            by[n]["fig"], by[n]["cap"] = f"img/ui/{name}.svg", cap
    indent = 1 if raw.startswith("[\n ") else None
    qfile.write_text(json.dumps(qs, ensure_ascii=False, indent=indent) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
    print(len(FIGS), "figures,", sum("fig" in q for q in qs), "questions")
    print("ch3 without any picture:", [q["n"] for q in qs if q["ch"] == 3 and "fig" not in q and "img" not in q])


if __name__ == "__main__":
    main()
