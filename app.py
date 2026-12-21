import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path
import pygame
import random
import os
import webbrowser
import ctypes
from ctypes import wintypes

def music_folder():
    if os.name == "nt":
        buf = ctypes.create_unicode_buffer(260)
        if ctypes.windll.shell32.SHGetFolderPathW(None, 13, None, 0, buf) == 0:
            return Path(buf.value)
    return Path.home() / "Music"

root = tk.Tk()
root.title("DJ IA BEPO - prototipo 0.0.1")
root.geometry("760x520")
pygame.mixer.init()
tracks = []
current = None
playing = False
status = tk.StringVar(value="Selecciona tu música")
auto = tk.BooleanVar(value=True)
tk.Label(root,text="DJ IA BEPO",font=("Segoe UI",24,"bold")).pack(pady=12)
lst = tk.Listbox(root)
lst.pack(fill="both",expand=True,padx=16,pady=8)
def scan(folder):
    tracks.clear()
    lst.delete(0,tk.END)
    for p in sorted(Path(folder).rglob("*")):
        if p.is_file() and p.suffix.lower() in (".mp3",".ogg",".wav"):
            tracks.append(p)
            lst.insert(tk.END,p.name)
    status.set(f"{len(tracks)} canciones")
def choose():
    folder=filedialog.askdirectory()
    if folder: scan(folder)
def play(i):
    global current,playing
    try:
        pygame.mixer.music.load(str(tracks[i]))
        pygame.mixer.music.play()
        current=i
        playing=True
        status.set(tracks[i].name)
        lst.selection_clear(0,tk.END)
        lst.selection_set(i)
        lst.see(i)
    except Exception as e:
        playing=False
        messagebox.showerror("Audio",str(e))
def next_track():
    if tracks:
        options=[i for i in range(len(tracks)) if i!=current]
        play(random.choice(options or [0]))
def selected():
    if lst.curselection(): play(lst.curselection()[0])
    else: next_track()
def stop():
    global playing
    playing=False
    pygame.mixer.music.stop()
    status.set("Detenido")
def tick():
    global playing
    if playing and not pygame.mixer.music.get_busy():
        playing=False
        if auto.get(): next_track()
    root.after(500,tick)
bar=tk.Frame(root)
bar.pack()
for label,cmd in [("Carpeta",choose),("Reproducir",selected),("Siguiente",next_track),("Detener",stop),("Versiones",lambda:webbrowser.open("https://github.com/bot-seguridad/DJ_IA_BEPO/releases"))]:
    tk.Button(bar,text=label,command=cmd).pack(side="left",padx=3)
tk.Checkbutton(root,text="Reproducción automática",variable=auto).pack()
tk.Label(root,textvariable=status,wraplength=700).pack(pady=8)
lst.bind("<Double-Button-1>",lambda e:selected())
scan(music_folder())
root.after(500,tick)
root.mainloop()
