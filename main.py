import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path
from extract_text import extract_text
from compare_text import compare_text


def select_original():
    path = filedialog.askopenfilename(
        title="Original-PDF auswählen",
        filetypes=[("PDF-Dateien", "*.pdf")]
    )
    if path != "":
        original_pdf_path.set(path)


def select_modified():
    path = filedialog.askopenfilename(
        title="Bearbeitete PDF auswählen",
        filetypes=[("PDF-Dateien", "*.pdf")]
    )
    if path != "":
        modified_pdf_path.set(path)


window = tk.Tk()
window.geometry("720x650")
window.title("PDF-Vergleich")

logo_path = Path(__file__).with_name("logo.png")
logo = tk.PhotoImage(file=str(logo_path))
window.iconphoto(True, logo)

original_pdf_path = tk.StringVar()
modified_pdf_path = tk.StringVar()

header = tk.Frame(window)
header.pack(pady=20)

small_logo = logo.subsample(8, 8)

tk.Label(header, image=small_logo).pack(side="left", padx=10)

tk.Label(
    header,
    text="PDF-Vergleich",
    font=("Arial", 20, "bold")
).pack(side="left")

tk.Button(window, text="Original-PDF auswählen", command=select_original).pack(pady=5)
tk.Label(window, textvariable=original_pdf_path).pack()

tk.Button(window, text="Bearbeitete PDF auswählen", command=select_modified).pack(pady=5)
tk.Label(window, textvariable=modified_pdf_path).pack()


def read_both_pdfs():
    original_path = original_pdf_path.get()
    modified_path = modified_pdf_path.get()

    if original_path == "" or modified_path == "":
        messagebox.showerror("Fehler", "Bitte beide PDFs auswählen.")
        return

    original_text = extract_text(original_path)
    modified_text = extract_text(modified_path)

    hinzugefuegt, entfernt = compare_text(original_text, modified_text)

    show_result(hinzugefuegt, entfernt)

def show_result(hinzugefuegt, entfernt):
    result_box.delete("1.0", "end")

    result_box.insert("end", "Hinzugefügte Zeilen:\n")

    for zeile in hinzugefuegt:
        result_box.insert("end", "+ " + zeile + "\n", "added")

    result_box.insert("end", "\nEntfernte Zeilen:\n")

    for zeile in entfernt:
        result_box.insert("end", "- " + zeile + "\n", "removed")

tk.Button(window, text="PDFs vergleichen", command=read_both_pdfs).pack(pady=10)


result_box = tk.Text(window, height=15, width=60)
result_box.pack(padx=10, pady=10)

result_box.tag_config("added", foreground="green")
result_box.tag_config("removed", foreground="red")


def export_report():
    path = filedialog.asksaveasfilename(
        title="Bericht speichern",
        defaultextension=".txt",
        filetypes=[("Textdateien", "*.txt")]
    )

    if path != "":
        text = result_box.get("1.0", "end")
        with open(path, "w", encoding="utf-8") as file:
            file.write(text)


tk.Button(window, text="Bericht exportieren", command=export_report).pack(pady=10)

window.mainloop()