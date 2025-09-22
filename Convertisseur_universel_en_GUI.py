import tkinter as tk
from tkinter import ttk, messagebox

def convertir_unites(val, src, dst, facteurs):
    if src == dst:
        return val
    if src not in facteurs or dst not in facteurs:
        raise ValueError("Unité inconnue")
    return val * facteurs[src] / facteurs[dst]

def formatvaleur(val):
    if val == 0:
        return "0"
    elif abs(val) < 0.001 or abs(val) > 1_000_000:
        return f"{val:.3e}"
    else:
        return f"{val:.4f}"
    
def convertir():
    cat = categorie.get()
    try:
        val = float(entree_valeur.get())
        u1 = unite1.get()
        
        # Effacer anciens résultats
        for item in tableau.get_children():
            tableau.delete(item)
        
        if cat == "Température":
            conv_func = conversions[cat]["convertir"]
            for u2 in conversions[cat]["unités"]:
                res = conv_func(val, u1, u2)
                tableau.insert("", "end", values=(u2, formatvaleur(res)))
        else:
            facteurs = conversions[cat]["facteurs"]
            for u2 in conversions[cat]["unités"]:
                res = convertir_unites(val, u1, u2, facteurs)
                tableau.insert("", "end", values=(u2, formatvaleur(res)))
    except ValueError as e:
        messagebox.showerror("Erreur", f"Entrée invalide : {e}")

conversions = {"Température": {"unités": ["Celsius", "Fahrenheit"],
                               "convertir": lambda val, src, dst :
                               val if src == dst else
                               val * 9 / 5 + 32 if src == "Celsius" and dst == "Fahrenheit" else
                                (val - 32) * 5 / 9},
                "Masse": {"unités": ["mg", "g", "kg", "t", "lb", "oz"],
                          "facteurs": {"mg": 1 / 1000, "g": 1, "kg": 1000, "t": 1_000_000, "lb": 453.59237, "oz": 28.3495}},
                "Longueur": {"unités": ["mm", "cm", "m", "km", "in", "ft", "yd", "mi"],
                             "facteurs": {"mm": 1/1000, "cm": 1/100, "m": 1, "km": 1000, "in": 0.0254, "ft": 0.3048, "yd": 0.9144, "mi": 1609.344}},
                "Temps": {"unités": ["s", "min", "h", "j", "sem", "mois", "an"],
                            "facteurs": {"s":1, "min":60, "h":3600, "j":86400, "sem":604800, "mois":2_629_440, "an":31_556_926}},
                "Volume": {"unités": ["ml", "cl", "l", "m3"],
                            "facteurs":{"ml":0.001, "cl":0.01, "l":1, "m3":1000}},
                "Surface": {"unités": ["cm2", "m2", "km2", "ha", "acre"],
                            "facteurs": {"cm2": 0.0001, "m2": 1, "km2": 1_000_000, "ha": 10_000, "acre": 4046.86}},
                "Vitesse": {"unités": ["m/s", "km/h", "mph", "ft/s", "noeud"],
                            "facteurs": {"m/s":1, "km/h":1000/3600, "mph":1609.344/3600, "ft/s":0.3048, "noeud":1852/3600}},
                    "Stockage": {"unités": ["o", "ko", "mo", "go", "to", "b", "kb", "mb", "gb", "tb"],
                                "facteurs" : {"o":1, "ko":1_000, "mo":1_000_000, "go":1_000_000_000, "to":1_000_000_000_000, "b":1/8, "kb":1000/8, "mb":1000**2/8, "gb":1000**3/8, "tb":1000**4/8}}}

app = tk.Tk()
app.title("Convertisseur Universel")

frame = tk.Frame(app, padx=20, pady=20)
frame.pack()

tk.Label(frame,
         text=("Bienvenue dans le convertisseur universel d'unités.\n"
               "\nChoisissez une catégorie, entrez une valeur et une unité, puis appuyez sur Convertir.\n"
               "Le résultat s'affichera dans toutes les autres unités disponibles.\n\n"),
         justify="left").grid(row=0, column=0, columnspan=2, pady=2)

tk.Label(frame, text="Catégorie :").grid(row=1, column=0, sticky="w")
categorie = ttk.Combobox(frame, values=list(conversions.keys()))
categorie.grid(row=1, column=1)
categorie.current(0)

tk.Label(frame, text="Valeur :").grid(row=2, column=0, sticky="w")
entree_valeur = tk.Entry(frame)
entree_valeur.grid(row=2, column=1)

tk.Label(frame, text="De :").grid(row=3, column=0, sticky="w")
unite1 = ttk.Combobox(frame)
unite1.grid(row=3, column=1)

btn_convertir = tk.Button(frame, text="Convertir", command=convertir)
btn_convertir.grid(row=4, column=0, columnspan=2, pady=10)

# Tableau pour afficher les résultats
tableau = ttk.Treeview(frame, columns=("Unité", "Valeur"), show="headings", height=8)
tableau.heading("Unité", text="Unité")
tableau.heading("Valeur", text="Valeur convertie")
tableau.grid(row=5, column=0, columnspan=2, sticky="nsew")

def update_unites(event=None):
    cat = categorie.get()
    unites = conversions[cat]["unités"]
    unite1.config(values=unites)
    if unites:
        unite1.set(unites[0])

categorie.bind("<<ComboboxSelected>>", update_unites)
update_unites()

app.mainloop()