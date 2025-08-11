import qrcode
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import filedialog, messagebox
import requests

def shorten_url(url):
    """Shorten the URL using TinyURL API."""
    try:
        api_url = f"http://tinyurl.com/api-create.php?url={url}"
        response = requests.get(api_url)
        if response.status_code == 200:
            return response.text
        else:
            return url
    except:
        return url

def generate_qr():
    data = data_entry.get().strip()
    if not data:
        messagebox.showerror("Error", "Please enter some text or a URL.")
        return

    # Auto-shorten if long URL
    if data.startswith("http") and len(data) > 25:
        data = shorten_url(data)

    # Try smallest possible version, increase if needed
    for v in range(1, 41):
        try:
            qr = qrcode.QRCode(
                version=v,
                error_correction=qrcode.constants.ERROR_CORRECT_H,
                box_size=8,
                border=4
            )
            qr.add_data(data)
            qr.make(fit=False)
            break
        except:
            continue

    img_qr = qr.make_image(fill_color="black", back_color="white").convert('RGB')

    # Add logo if selected
    if logo_path.get():
        try:
            logo = Image.open(logo_path.get())
            logo.thumbnail((60, 60))
            pos = (
                (img_qr.size[0] - logo.size[0]) // 2,
                (img_qr.size[1] - logo.size[1]) // 2
            )
            img_qr.paste(logo, pos)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to process logo: {e}")
            return

    img_qr.save("qr_output.png")
    preview_qr(img_qr)
    messagebox.showinfo("Success", "QR Code saved as qr_output.png")

def preview_qr(img):
    img_tk = ImageTk.PhotoImage(img)
    qr_label.config(image=img_tk)
    qr_label.image = img_tk

def browse_logo():
    file_path = filedialog.askopenfilename(
        title="Select Logo Image",
        filetypes=[("Image Files", "*.png;*.jpg;*.jpeg")]
    )
    if file_path:
        logo_path.set(file_path)

# === GUI SETUP ===
app = tk.Tk()
app.title("QR Code Generator with Logo (Auto Fit)")
app.geometry("400x550")
app.resizable(False, False)

data_entry = tk.Entry(app, font=("Arial", 14), width=35)
data_entry.pack(pady=20)
data_entry.insert(0, "Enter link or text here...")

logo_path = tk.StringVar()

tk.Button(app, text="Choose Logo (optional)", command=browse_logo).pack(pady=10)
tk.Button(app, text="Generate QR Code", command=generate_qr, bg="#007bff", fg="white", font=("Arial", 12)).pack(pady=10)

qr_label = tk.Label(app)
qr_label.pack(pady=20)

app.mainloop()
