# file: make_qr.py
import qrcode
from qrcode.constants import ERROR_CORRECT_M

def make_qr(data: str, outfile: str = "qr.png", box_size: int = 10, border: int = 4):
    qr = qrcode.QRCode(
        version=None,                 # auto-fit
        error_correction=ERROR_CORRECT_M,  # ~15% error correction
        box_size=box_size,            # pixels per “module”
        border=border,                # quiet zone (modules)
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(outfile)
    print(f"Saved → {outfile}")

if __name__ == "__main__":
    # Example: change this string to whatever you want encoded
    make_qr("https://example.com", outfile="example_qr.png")
