import qrcode
from pathlib import Path

url = "https://docs.google.com/spreadsheets/d/1jckny2krplRWFemdns7lKJZXWoCTv4KA_-v7BSIhlI4/edit?gid=490601597#gid=490601597"
qr = qrcode.QRCode(border=2, box_size=12)
qr.add_data(url)
qr.make(fit=True)
img = qr.make_image(fill_color="#1F2933", back_color="white")
out = Path(r"d:\PythonProject\AIDEV_2025\LECTURE\02_aiAgent_use\img\qr_attend.png")
img.save(out)
print(out, img.size)
