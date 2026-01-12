import tkinter as tk
import os
from PIL import Image, ImageTk
from pynput import keyboard
import threading
import time
import sys

def afficher_gif():
    # Chemin absolu vers le GIF
    base_dir = os.path.dirname(__file__)
    gif_path = os.path.join(base_dir, "dacat.gif")

    if not os.path.exists(gif_path):
        print(f"Erreur : Le fichier {gif_path} est introuvable.", file=sys.stderr)
        return

    try:
        fenetre = tk.Tk()
        fenetre.title("Dacat !")
        fenetre.attributes('-topmost', True)

        # Charger le GIF avec Pillow
        try:
            img_gif = Image.open(gif_path)
            frames = []

            try:
                while True:
                    frames.append(ImageTk.PhotoImage(img_gif.copy()))
                    img_gif.seek(len(frames))
            except EOFError:
                pass

            if not frames:
                print("Erreur : Le GIF ne contient aucune image valide.", file=sys.stderr)
                return

            label = tk.Label(fenetre)
            label.pack()

            def animer(indice=0):
                frame = frames[indice % len(frames)]
                label.config(image=frame)
                label.image = frame
                fenetre.after(100, animer, indice + 1)

            animer()
            fenetre.after(3000, fenetre.destroy)
            fenetre.mainloop()

        except Exception as e:
            print(f"Erreur lors du chargement du GIF : {e}", file=sys.stderr)

    except tk.TclError as e:
        print(f"Erreur Tkinter : {e}", file=sys.stderr)

def on_press(key):
    try:
        if key == keyboard.Key.backspace:
            threading.Thread(target=afficher_gif, daemon=True).start()
    except Exception as e:
        print(f"Erreur de détection de touche : {e}", file=sys.stderr)

def main():
    print("Prêt ! Appuyez sur 'Retour Arrière' (Backspace).")
    print("Appuyez sur Ctrl+C dans le terminal pour quitter.")

    try:
        with keyboard.Listener(on_press=on_press) as listener:
            listener.join()
    except Exception as e:
        print(f"Erreur fatale : {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
