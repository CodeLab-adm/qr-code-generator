# CODELAB | 100 DAYS OF CODE
# PYTHON EDITION
# DAY 03: QR CODE GENERATOR

import qrcode

def generate_qr_code(data, filename="qrcode.png"):
    qr = qrcode.QRCode(
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    image = qr.make_image(fill_color="black", back_color="white")
    image.save(filename)

if __name__ == "__main__":
    data = input("Enter a link or text: ").strip()
    if not data:
        print("Nothing to encode.")
    else:
        filename = input("File name (default: qrcode.png): ").strip() or "qrcode.png"
        if not filename.lower().endswith(".png"):
            filename += ".png"

        try:
            generate_qr_code(data, filename)
            print(f"Saved as {filename}")
        except OSError:
            print("Could not save the file. Check the file name and folder.")