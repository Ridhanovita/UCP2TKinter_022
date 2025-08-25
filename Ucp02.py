import tkinter as tk
import sqlite3
import random


def __init__(self, nama, asalkampus, prodi, semester):
    self.nama = nama
    self.asalkampus = asalkampus
    self.prodi = prodi
    self.semester = semester


def Data_db():
    conn = sqlite3.connect("kompetisi.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Kompetisi (
            nama TEXT NOT NULL,
            asal_kampus TEXT NOT NULL,
            prodi TEXT NOT NULL,
            semester INTEGER NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def simpan_db(Kmp):
    conn = sqlite3.connect("Kompetisi.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO Kompetisi VALUES (?, ?, ?, ?)", 
                (Kmp.nama, Kmp.asalkampus, Kmp.prodi, Kmp.semester))
    conn.commit()
    conn.close()


def proses():
    __init__(nama, asalkampus, prodi, semester)

    nama = entry_nama.get()
    asalkampus = entry_asalkampus.get()
    prodi = entry_prodi.get()
    semester = int(entry_semester.get())

    hasil.set(f"{Kmp.nama}, Asal Kampus{Kmp.asalkampus}, Prodi{Kmp.prodi}, Semester{Kmp.semester}\n"
    f"TERDAFTAR\n")
    simpan_db(Kmp)

root = tk.Tk()
root.title("Aplikasi Pendataan Kompetisi")

tk.Label(root, text="Nama").grid(row=0, column=0)
entry_nama = tk.Entry(root); entry_nama.grid(row=0, column=1)

tk.Label(root, text="Asal Kampus").grid(row=1, column=0)
entry_asalkampus = tk.Entry(root); entry_asalkampus.grid(row=1, column=1)

tk.Label(root, text="Prodi").grid(row=2, column=0)
entry_prodi = tk.Entry(root); entry_prodi.grid(row=2, column=1)

tk.Label(root, text="Semester").grid(row=3, column=0)
entry_semester = tk.Entry(root); entry_semester.grid(row=3, column=1)

hasil = tk.StringVar()
tk.Label(root, textvariable=hasil).grid(row=6, columnspan=2)

tk.Button(root, text="Daftarkan!", command=proses).grid(row=5, columnspan=2)

Data_db()
root.mainloop()
