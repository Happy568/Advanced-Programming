import tkinter as tk
from tkinter import messagebox
import requests
from PIL import Image, ImageTk
from io import BytesIO


class PokedexApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Pokedex Explorer")
        self.root.geometry("400x550")

        self.create_widgets()

    def create_widgets(self):
        self.title_label = tk.Label(
            self.root,
            text="Pokedex Explorer",
            font=("Arial", 18, "bold")
        )
        self.title_label.pack(pady=10)

        self.search_entry = tk.Entry(self.root, width=30)
        self.search_entry.pack(pady=5)
        self.search_entry.insert(0, "Enter Pokémon name or ID")

        self.search_button = tk.Button(
            self.root,
            text="Search",
            command=self.fetch_pokemon
        )
        self.search_button.pack(pady=10)

        self.image_label = tk.Label(self.root)
        self.image_label.pack(pady=10)

        self.info_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 11),
            justify="left"
        )
        self.info_label.pack(pady=10)

    def fetch_pokemon(self):
        query = self.search_entry.get().strip().lower()
        url = f"https://pokeapi.co/api/v2/pokemon/{query}"

        try:
            response = requests.get(url)
            if response.status_code != 200:
                raise ValueError("Pokémon not found")

            data = response.json()
            self.display_pokemon(data)

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def display_pokemon(self, data):
        name = data["name"].title()
        types = ", ".join(
            t["type"]["name"].title() for t in data["types"]
        )

        stats = "\n".join(
            f"{s['stat']['name'].title()}: {s['base_stat']}"
            for s in data["stats"]
        )

        sprite_url = data["sprites"]["front_default"]
        image_response = requests.get(sprite_url)
        image_data = Image.open(BytesIO(image_response.content))
        image_data = image_data.resize((150, 150))
        photo = ImageTk.PhotoImage(image_data)

        self.image_label.config(image=photo)
        self.image_label.image = photo

        info_text = (
            f"Name: {name}\n"
            f"Types: {types}\n\n"
            f"Base Stats:\n{stats}"
        )

        self.info_label.config(text=info_text)


root = tk.Tk()
app = PokedexApp(root)
root.mainloop()
