
import qrcode

# Paste your Google Form link
form_link = "https://docs.google.com/forms/d/e/1FAIpQLSfxpZkktLqtlzB0bNmXjplu1e5UFFYFrRvDnWD8KVPOlqqbCg/viewform?usp=header"

# Create QR code
qr = qrcode.QRCode(
    version=1,
    box_size=10,
    border=4
)

# Add Google Form link
qr.add_data(form_link)
qr.make(fit=True)

# Create QR code image
img = qr.make_image(
    fill_color="black",
    back_color="white"
)

# Save QR code
img.save("Gym_Attendance_QR.png")

print("QR Code generated successfully!")
