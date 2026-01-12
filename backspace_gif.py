import keyboard
import tkinter as tk
from PIL import Image, ImageTk
import os
import threading
import time

def afficher_gif():
    def fermer_apres_delai():
        time.sleep(3)
        fenetre.destroy()

    gif_path = os.path.join(os.path.dirname(__file__), "dacat.gif")

    try:
        fenetre = tk.Tk()
        fenetre.title("GIF Display")

        # Charger le GIF avec Pillow
        gif = Image.open(gif_path)
        frames = []
        try:
            while True:
                frames.append(ImageTk.PhotoImage(gif.copy()))
                gif.seek(len(frames))  # Passer à l'image suivante
        except EOFError:
            pass  # Fin du GIF

        # Créer un label pour afficher le GIF
        label = tk.Label(fenetre)
        label.pack()

        def animer(indice=0):
            if indice < len(frames):
                label.config(image=frames[indice])
                fenetre.after(100, animer, indice + 1)  # 100ms entre les frames

        # Lancer l'animation
        animer()

        # Fermer la fenêtre après 3 secondes
        threading.Thread(target=fermer_apres_delai, daemon=True).start()

        fenetre.mainloop()

    except Exception as e:
        print(f"Erreur : {e}")

# Écouter la touche Backspace
keyboard.on_press_key("backspace", lambda _: afficher_gif())

print("Appuyez sur Backspace pour afficher le GIF. (Ctrl+C pour quitter)")
keyboard.wait()
