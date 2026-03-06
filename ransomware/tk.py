import tkinter as tk
import cv2
import subprocess
import sys
from PIL import Image, ImageTk

RUTA_VIDEO = "video.mp4"

root = tk.Tk()
root.title("Demo video fullscreen")
root.attributes("-fullscreen", True)
root.attributes("-topmost", True)
root.overrideredirect(True)
root.configure(bg="black")

root.protocol("WM_DELETE_WINDOW", lambda: None)
root.bind("<Escape>", lambda e: "break")

label = tk.Label(root, bg="black")
label.pack(fill="both", expand=True)

cap = cv2.VideoCapture(RUTA_VIDEO)

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

proceso = None


def iniciar_subproceso():
    global proceso

    # Aquí llamas tu otro script
    proceso = subprocess.Popen([sys.executable, "proceso.py"])


def update_frame():
    ret, frame = cap.read()

    if not ret:
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        root.after(10, update_frame)
        return

    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    img = Image.fromarray(frame)
    img = img.resize((screen_width, screen_height))
    imgtk = ImageTk.PhotoImage(image=img)

    label.imgtk = imgtk
    label.configure(image=imgtk)

    root.after(30, update_frame)


def mantener_foco():
    try:
        root.attributes("-fullscreen", True)
        root.attributes("-topmost", True)
        root.lift()
        root.focus_force()
    except tk.TclError:
        return

    root.after(500, mantener_foco)


def salir(event=None):
    global proceso

    try:
        cap.release()
    except Exception:
        pass

    # Si el subproceso sigue vivo, lo cerramos
    try:
        if proceso is not None and proceso.poll() is None:
            proceso.terminate()
    except Exception:
        pass

    root.destroy()


# Inicia el subproceso al arrancar la interfaz
iniciar_subproceso()

mantener_foco()
update_frame()
root.mainloop()