import tkinter as tk
import os
from PIL import Image, ImageTk
import keyboard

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
        fenetre.attributes('-topmost', True)

        # Rendre la fenêtre transparente et sans bordure
        fenetre.overrideredirect(True)
        fenetre.attributes('-alpha', 0.9)
        fenetre.attributes('-transparentcolor', 'gray')

        # Charger le GIF avec Pillow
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

        label = tk.Label(fenetre, bg='gray')
        label.pack()

        def animer(indice=0):
            frame = frames[indice % len(frames)]
            label.config(image=frame)
            label.image = frame
            fenetre.after(100, animer, indice + 1)

        animer()

        # Positionner la fenêtre en bas à droite
        fenetre.update_idletasks()  # S'assurer que la fenêtre est initialisée
        screen_width = fenetre.winfo_screenwidth()
        screen_height = fenetre.winfo_screenheight()
        window_width = frames[0].width()
        window_height = frames[0].height()
        x = screen_width - window_width - 10  # 10 pixels de marge
        y = screen_height - window_height - 10  # 10 pixels de marge
        fenetre.geometry(f"{window_width}x{window_height}+{x}+{y}")

        # Fermer automatiquement après 3 secondes
        fenetre.after(3000, fenetre.destroy)
        fenetre.mainloop()

    except Exception as e:
        print(f"Erreur : {e}")

# Écouter la touche Backspace
keyboard.on_press_key("backspace", lambda _: afficher_gif())

print("Prêt ! Appuyez sur 'Retour Arrière' (Backspace).")
print("Note : Si rien ne se passe, lancez PyCharm en mode Administrateur.")

keyboard.wait()
