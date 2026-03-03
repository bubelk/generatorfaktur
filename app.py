import tkinter as tk
from tkinter import filedialog, messagebox
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from datetime import datetime

def generuj_pdf():
    imie = entry_imie.get()
    produkt = entry_produkt.get()
    cena_txt = entry_cena.get()
    vat_txt = entry_vat.get()
    notatka = text_notatka.get("1.0", tk.END).strip()
    if not imie or not produkt or not cena_txt or not vat_txt:
        messagebox.showwarning("Błąd", "Uzupełnij wszystkie pola!")
        return
    try:
        cena_netto = float(cena_txt)
        vat_proc = float(vat_txt)
    except ValueError:
        messagebox.showerror("Błąd", "Cena i VAT muszą być liczbami!")
        return
    wartosc_vat = (cena_netto * vat_proc) / 100
    wartosc_brutto = cena_netto + wartosc_vat
    sciezka = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("Pliki PDF", "*.pdf")],
        title="Zapisz fakturę jako..."
    )
    if sciezka:
        try:
            c = canvas.Canvas(sciezka, pagesize=A4)
            szerokosc, wysokosc = A4
            pdfmetrics.registerFont(TTFont('Arial', 'arial.ttf'))
            c.setFont("Arial", 16)
            c.drawString(180, wysokosc - 50, "FAKTURA UPROSZCZONA")
            c.line(50, wysokosc - 60, 550, wysokosc - 60)
            data = datetime.now().strftime("%d-%m-%Y")
            c.setFont("Arial", 10)
            c.drawString(400, wysokosc - 80, f"Data: {data}")
            c.setFont("Arial", 12)
            c.drawString(50, wysokosc - 120, f"Nabywca: {imie}")
            c.drawString(50, wysokosc - 170, "Produkt")
            c.drawString(200, wysokosc - 170, "Netto")
            c.drawString(280, wysokosc - 170, "VAT %")
            c.drawString(350, wysokosc - 170, "Kwota VAT")
            c.drawString(450, wysokosc - 170, "Brutto")
            c.line(50, wysokosc - 180, 550, wysokosc - 180)
            c.drawString(50, wysokosc - 200, produkt)
            c.drawString(200, wysokosc - 200, f"{cena_netto:.2f} zł")
            c.drawString(280, wysokosc - 200, f"{vat_proc:.0f}%")
            c.drawString(350, wysokosc - 200, f"{wartosc_vat:.2f} zł")
            c.drawString(450, wysokosc - 200, f"{wartosc_brutto:.2f} zł")
            c.line(50, wysokosc - 220, 550, wysokosc - 220)
            c.setFont("Arial", 12)
            c.drawString(50, wysokosc - 260, "Notatka:")
            tekst_obj = c.beginText(50, wysokosc - 280)
            tekst_obj.setFont("Arial", 11)
            tekst_obj.textLines(notatka)
            c.drawText(tekst_obj)
            c.save()
            messagebox.showinfo("Sukces", "Faktura została wygenerowana!")
        except Exception as e:
            messagebox.showerror("Błąd", f"Wystąpił błąd: {e}")

root = tk.Tk()
root.title("Generator Faktur Uproszczonych")
root.geometry("400x550")

tk.Label(root, text="Imię i Nazwisko:", font=("Arial", 10, "bold")).pack(pady=5)
entry_imie = tk.Entry(root, width=40)
entry_imie.pack(pady=5)

tk.Label(root, text="Nazwa Produktu:", font=("Arial", 10, "bold")).pack(pady=5)
entry_produkt = tk.Entry(root, width=40)
entry_produkt.pack(pady=5)

tk.Label(root, text="Cena Netto (zł):", font=("Arial", 10, "bold")).pack(pady=5)
entry_cena = tk.Entry(root, width=40)
entry_cena.pack(pady=5)

tk.Label(root, text="Stawka VAT (%):", font=("Arial", 10, "bold")).pack(pady=5)
entry_vat = tk.Entry(root, width=40)
entry_vat.pack(pady=5)

tk.Label(root, text="Notatka:", font=("Arial", 10, "bold")).pack(pady=5)
text_notatka = tk.Text(root, width=40, height=5)
text_notatka.pack(pady=5)

btn_export = tk.Button(
    root,
    text="Generuj Fakturę PDF",
    command=generuj_pdf,
    bg="#27ae60",
    fg="white",
    padx=20
)
btn_export.pack(pady=20)

root.mainloop()