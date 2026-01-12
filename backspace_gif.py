import tkinter as tk
import os
from PIL import Image, ImageTk
from pynput import keyboard
import threading
import time

def afficher_gif():
    # Chemin absolu vers le GIF
    base_dir = os.path.dirname(__file__)
    gif_path = os.path.join(base_dir, "dacat.gif")

    if not os.path.exists(gif_path):
        print(f"Erreur : Le fichier {gif_path} est introuvable.")
        return

    try:
        fenetre = tk.Tk()
        fenetre.title("Dacat !")
        # Met la fenêtre au premier plan
        fenetre.attributes('-topmost', True)

        # Charger le GIF avec Pillow
        img_gif = Image.open(gif_path)
        frames = []

        try:
            while True:
                frames.append(ImageTk.PhotoImage(img_gif.copy()))
                img_gif.seek(len(frames))
        except EOFError:
            pass

        label = tk.Label(fenetre)
        label.pack()

        def animer(indice=0):
            # Boucle l'animation
            frame = frames[indice % len(frames)]
            label.config(image=frame)
            label.image = frame  # Protection contre le vidage mémoire
            fenetre.after(100, animer, indice + 1)

        animer()

        # Fermer automatiquement après 3 secondes
        fenetre.after(3000, fenetre.destroy)
        fenetre.mainloop()

    except Exception as e:
        print(f"Erreur : {e}")

def on_press(key):
    if key == keyboard.Key.backspace:
        afficher_gif()

print("Prêt ! Appuyez sur 'Retour Arrière' (Backspace).")
print("Appuyez sur Ctrl+C dans le terminal pour quitter.")

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
