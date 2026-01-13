import tkinter as tk
import os
from PIL import Image, ImageTk
import keyboard
import sys

def afficher_gif():
    # Chemin absolu vers le GIF
    base_dir = os.path.dirname(__file__)
    gif_path = os.path.join(base_dir, "noobiecat.gif")

    if not os.path.exists(gif_path):
        print(f"Erreur : Le fichier {gif_path} est introuvable.")
        return

    try:
        # Vérifier si tkinter est disponible
        try:
            tk.Tk().destroy()
        except tk.TclError as e:
            print(f"Erreur Tkinter : {e}")
            print("Assurez-vous que Tkinter est installé et que l'environnement graphique est disponible.")
            return

        fenetre = tk.Tk()
        fenetre.title("Dacat !")
        fenetre.attributes('-topmost', True)

        # Rendre la fenêtre transparente et sans bordure
        fenetre.overrideredirect(True)
        fenetre.attributes('-alpha', 0.9)
        fenetre.attributes('-transparentcolor', 'gray')

        # Charger le GIF avec Pillow
        try:
            img_gif = Image.open(gif_path)
            frames = []

            try:
                while True:
                    # Redimensionner chaque frame (50% de la taille originale)
                    frame = img_gif.copy()
                    new_size = (frame.width // 2, frame.height // 2)
                    frame = frame.resize(new_size, Image.LANCZOS)
                    frames.append(ImageTk.PhotoImage(frame))
                    img_gif.seek(len(frames))
            except EOFError:
                pass

            if not frames:
                print("Erreur : Le GIF ne contient aucune frame valide.")
                return

        except Exception as e:
            print(f"Erreur lors du chargement du GIF : {e}")
            return

        label = tk.Label(fenetre, bg='gray')
        label.pack()

        def animer(indice=0):
            try:
                frame = frames[indice % len(frames)]
                label.config(image=frame)
                label.image = frame
                fenetre.after(100, animer, indice + 1)
            except Exception as e:
                print(f"Erreur lors de l'animation : {e}")

        animer()

        # Positionner la fenêtre en bas à droite
        try:
            fenetre.update_idletasks()
            screen_width = fenetre.winfo_screenwidth()
            screen_height = fenetre.winfo_screenheight()
            window_width = frames[0].width()
            window_height = frames[0].height()
            x = screen_width - window_width - 10
            y = screen_height - window_height - 10
            fenetre.geometry(f"{window_width}x{window_height}+{x}+{y}")
        except Exception as e:
            print(f"Erreur de positionnement : {e}")
            fenetre.geometry("+0+0")  # Position par défaut

        # Fermer automatiquement après 3 secondes
        fenetre.after(1500, fenetre.destroy)
        fenetre.mainloop()

    except Exception as e:
        print(f"Erreur générale : {e}")

def afficher_bruh_gif():
    # Chemin absolu vers le GIF "bruh"
    base_dir = os.path.dirname(__file__)
    bruh_gif_path = os.path.join(base_dir, "bruh.gif")

    if not os.path.exists(bruh_gif_path):
        print(f"Erreur : Le fichier {bruh_gif_path} est introuvable.")
        return

    try:
        # Vérifier si tkinter est disponible
        try:
            tk.Tk().destroy()
        except tk.TclError as e:
            print(f"Erreur Tkinter : {e}")
            print("Assurez-vous que Tkinter est installé et que l'environnement graphique est disponible.")
            return

        fenetre = tk.Tk()
        fenetre.title("Bruh !")
        fenetre.attributes('-topmost', True)

        # Rendre la fenêtre transparente et sans bordure
        fenetre.overrideredirect(True)
        fenetre.attributes('-alpha', 0.9)
        fenetre.attributes('-transparentcolor', 'gray')

        # Charger le GIF avec Pillow
        try:
            img_gif = Image.open(bruh_gif_path)
            frames = []

            try:
                while True:
                    # Redimensionner chaque frame (50% de la taille originale)
                    frame = img_gif.copy()
                    new_size = (frame.width // 2, frame.height // 2)
                    frame = frame.resize(new_size, Image.LANCZOS)
                    frames.append(ImageTk.PhotoImage(frame))
                    img_gif.seek(len(frames))
            except EOFError:
                pass

            if not frames:
                print("Erreur : Le GIF ne contient aucune frame valide.")
                return

        except Exception as e:
            print(f"Erreur lors du chargement du GIF : {e}")
            return

        label = tk.Label(fenetre, bg='gray')
        label.pack()

        def animer(indice=0):
            try:
                frame = frames[indice % len(frames)]
                label.config(image=frame)
                label.image = frame
                fenetre.after(100, animer, indice + 1)
            except Exception as e:
                print(f"Erreur lors de l'animation : {e}")

        animer()

        # Positionner la fenêtre en bas à droite
        try:
            fenetre.update_idletasks()
            screen_width = fenetre.winfo_screenwidth()
            screen_height = fenetre.winfo_screenheight()
            window_width = frames[0].width()
            window_height = frames[0].height()
            x = screen_width - window_width - 10
            y = screen_height - window_height - 10
            fenetre.geometry(f"{window_width}x{window_height}+{x}+{y}")
        except Exception as e:
            print(f"Erreur de positionnement : {e}")
            fenetre.geometry("+0+0")  # Position par défaut

        # Fermer automatiquement après 3 secondes
        fenetre.after(1500, fenetre.destroy)
        fenetre.mainloop()

    except Exception as e:
        print(f"Erreur générale : {e}")

def main():
    try:
        # Écouter la touche Backspace
        keyboard.on_press_key("backspace", lambda _: afficher_gif())
        print("Prêt ! Appuyez sur 'Retour Arrière' (Backspace).")

        # Écouter Ctrl+Z pour afficher "bruh.gif"
        keyboard.add_hotkey("ctrl+z", lambda: afficher_bruh_gif())
        print("Appuyez sur 'Ctrl+Z' pour afficher le GIF 'Bruh'.")

        # Écouter la touche Échap pour quitter
        keyboard.on_press_key("escape", lambda _: sys.exit(0))

        keyboard.wait()
    except Exception as e:
        print(f"Erreur lors de l'écoute du clavier : {e}")
        print("Assurez-vous d'avoir les droits administrateur et que le programme est lancé dans un environnement compatible.")

if __name__ == '__main__':
    main()
