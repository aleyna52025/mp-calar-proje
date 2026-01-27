import tkinter as tk
from tkinter import filedialog
import pygame

pygame.mixer.init()

def muzik_sec():
    global dosya_yolu
    dosya_yolu = filedialog.askopenfilename(
        title= "Müzik Seç",
        filetypes=(("MP3 Dosyaları","*mp3"),)
    )
    if dosya_yolu:
        etiket.config(text= f"Seçilen: {dosya_yolu.split('/')[-1]}")

def cal():
    if dosya_yolu:
        pygame.mixer.music.load(dosya_yolu)
        pygame.mixer.music.play()

def duraklat():
    pygame.mixer.music.pause()

def devam_et():
    pygame.mixer.music.unpause()  

def durdur():
    pygame.mixer.music.stop()

pencere = tk.Tk()
pencere.title("MP3 Müzik Çalar")
pencere.geometry("400x300")

etiket = tk.Label(pencere, text="Müzik Seçiniz...",bg="lightblue",font=('Arial',12))
etiket.pack(pady=10)

tk.Button(pencere, text="Müzik Seç",command=muzik_sec,width=15).pack(pady=5)
tk.Button(pencere, text="▶ Çal", command=cal, width=15).pack(pady=5)
tk.Button(pencere, text="⏸Duraklat",command=duraklat,width=15).pack(pady=5)
tk.Button(pencere, text="⏯ Devam Et",command=devam_et,width=15).pack(pady=5)
tk.Button(pencere, text="⏹ Durdur",command=durdur,width=15).pack(pady=5)

pencere.mainloop()