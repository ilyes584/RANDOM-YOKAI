import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
import json
from datetime import datetime

APP_NAME = "RANDOM YOKAI"
BG = "#100d18"
PANEL = "#1b1428"
PANEL_ALT = "#241936"
PURPLE = "#8b5cf6"
PURPLE_LIGHT = "#b794ff"
TEXT = "#f4efff"
MUTED = "#b7a9cc"

class RandomYoKaiApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_NAME)
        self.geometry("1060x700")
        self.minsize(850, 580)
        self.configure(bg=BG)
        self.rom_path = None
        self.history = []
        self._configure_style()
        self._build_ui()

    def _configure_style(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TNotebook", background=BG, borderwidth=0)
        style.configure("TNotebook.Tab", background=PANEL, foreground=TEXT,
                        padding=(18, 11), font=("Segoe UI", 10, "bold"))
        style.map("TNotebook.Tab", background=[("selected", PURPLE)],
                  foreground=[("selected", "#ffffff")])
        style.configure("TProgressbar", troughcolor=PANEL_ALT,
                        background=PURPLE, bordercolor=PANEL_ALT)

    def _build_ui(self):
        header = tk.Frame(self, bg=BG)
        header.pack(fill="x", padx=28, pady=(22, 14))
        tk.Label(header, text="RANDOM", bg=BG, fg=TEXT,
                 font=("Segoe UI", 25, "bold")).pack(side="left")
        tk.Label(header, text="YOKAI", bg=BG, fg=PURPLE_LIGHT,
                 font=("Segoe UI", 25, "bold")).pack(side="left", padx=(7, 0))
        tk.Label(header, text="  •  YO-KAI WATCH 2 : ESPRITS BOUFFIS",
                 bg=BG, fg=MUTED, font=("Segoe UI", 10)).pack(side="left", padx=14, pady=(12, 0))

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=25, pady=(0, 25))

        pages = [
            ("Accueil", self._home_tab),
            ("Randomizer", self._randomizer_tab),
            ("Paramètres", self._settings_tab),
            ("Mes ROMs", self._roms_tab),
            ("Historique", self._history_tab),
            ("À propos", self._about_tab),
            ("Nous contacter", self._contact_tab),
            ("Crédits", self._credits_tab),
        ]
        for title, builder in pages:
            page = tk.Frame(self.notebook, bg=BG)
            self.notebook.add(page, text=title)
            builder(page)

    def _heading(self, parent, title, subtitle=None):
        tk.Label(parent, text=title, bg=BG, fg=TEXT,
                 font=("Segoe UI", 21, "bold")).pack(anchor="w", padx=28, pady=(25, 4))
        if subtitle:
            tk.Label(parent, text=subtitle, bg=BG, fg=MUTED,
                     font=("Segoe UI", 10), wraplength=850, justify="left").pack(anchor="w", padx=30, pady=(0, 18))

    def _panel(self, parent):
        frame = tk.Frame(parent, bg=PANEL, highlightthickness=1,
                         highlightbackground="#35264c")
        frame.pack(fill="x", padx=28, pady=10)
        return frame

    def _button(self, parent, label, command, secondary=False):
        return tk.Button(parent, text=label, command=command,
                         bg=PANEL_ALT if secondary else PURPLE,
                         fg=TEXT, activebackground=PURPLE_LIGHT,
                         activeforeground="#160d24", relief="flat",
                         cursor="hand2", font=("Segoe UI", 10, "bold"),
                         padx=16, pady=9, bd=0)

    def _home_tab(self, page):
        self._heading(page, "Bienvenue dans Random YoKai",
                      "Un outil communautaire en préparation pour Yo-kai Watch 2 : Esprits Bouffis.")
        panel = self._panel(page)
        tk.Label(panel, text="Prépare ta prochaine aventure !", bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 16, "bold")).pack(anchor="w", padx=22, pady=(20, 7))
        tk.Label(panel, text="Charge ta propre ROM depuis l'onglet « Mes ROMs », puis ouvre le Randomizer.",
                 bg=PANEL, fg=MUTED, font=("Segoe UI", 10)).pack(anchor="w", padx=22, pady=(0, 20))
        self._button(panel, "Ouvrir le Randomizer", lambda: self.notebook.select(1)).pack(anchor="w", padx=22, pady=(0, 20))
        notice = self._panel(page)
        tk.Label(notice, text="VERSION DE DÉMARRAGE", bg=PANEL, fg=PURPLE_LIGHT,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=20, pady=(16, 5))
        tk.Label(notice, text="L'interface est prête, mais les fonctions de randomisation ne sont pas encore disponibles.",
                 bg=PANEL, fg=TEXT, font=("Segoe UI", 10), wraplength=850).pack(anchor="w", padx=20, pady=(0, 16))

    def _randomizer_tab(self, page):
        self._heading(page, "Randomizer", "Les options de randomisation seront activées dans une prochaine version.")
        panel = self._panel(page)
        tk.Label(panel, text="ROM sélectionnée", bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=20, pady=(18, 5))
        self.rom_label = tk.Label(panel, text="Aucune ROM chargée", bg=PANEL, fg=MUTED,
                                  font=("Segoe UI", 10))
        self.rom_label.pack(anchor="w", padx=20, pady=(0, 15))
        tk.Label(panel, text="Options prévues", bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 11, "bold")).pack(anchor="w", padx=20, pady=(0, 8))
        for item in ["Rencontres de Yo-kai", "Objets et récompenses", "Capacités et statistiques"]:
            tk.Label(panel, text="•  " + item, bg=PANEL, fg=MUTED,
                     font=("Segoe UI", 10)).pack(anchor="w", padx=25, pady=2)
        self._button(panel, "Lancer la randomisation", self._not_ready).pack(anchor="w", padx=20, pady=18)

    def _settings_tab(self, page):
        self._heading(page, "Paramètres", "Préférences de l'application.")
        panel = self._panel(page)
        self.verbose_var = tk.BooleanVar(value=False)
        tk.Checkbutton(panel, text="Afficher les messages détaillés", variable=self.verbose_var,
                       bg=PANEL, fg=TEXT, selectcolor=PANEL_ALT, activebackground=PANEL,
                       activeforeground=TEXT, font=("Segoe UI", 10)).pack(anchor="w", padx=20, pady=18)
        tk.Label(panel, text="Langue : Français", bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 10)).pack(anchor="w", padx=20, pady=(0, 18))

    def _roms_tab(self, page):
        self._heading(page, "Mes ROMs", "Sélectionne un fichier de jeu que tu possèdes légalement.")
        panel = self._panel(page)
        tk.Label(panel, text="Fichier du jeu", bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=20, pady=(18, 8))
        self.file_label = tk.Label(panel, text="Aucun fichier sélectionné", bg=PANEL, fg=MUTED,
                                   font=("Segoe UI", 10), wraplength=800, justify="left")
        self.file_label.pack(anchor="w", padx=20, pady=(0, 12))
        self._button(panel, "Choisir une ROM (.3ds / .cia)", self._choose_rom).pack(anchor="w", padx=20, pady=(0, 18))
        tk.Label(page, text="Important : cette application ne fournit, ne télécharge et ne distribue aucune ROM ou donnée du jeu.",
                 bg=BG, fg=MUTED, font=("Segoe UI", 9), wraplength=850).pack(anchor="w", padx=30, pady=10)

    def _history_tab(self, page):
        self._heading(page, "Historique", "Les actions effectuées dans cette session apparaîtront ici.")
        panel = self._panel(page)
        self.history_box = tk.Listbox(panel, bg=PANEL_ALT, fg=TEXT, relief="flat",
                                       font=("Segoe UI", 10), height=12,
                                       selectbackground=PURPLE)
        self.history_box.pack(fill="both", expand=True, padx=18, pady=18)
        self._add_history("Application démarrée")

    def _about_tab(self, page):
        self._heading(page, "À propos")
        panel = self._panel(page)
        text = ("Random YoKai est un projet indépendant et non officiel.\n\n"
                "Il vise à proposer une interface simple pour préparer des randomisations "
                "de Yo-kai Watch 2 : Esprits Bouffis.\n\n"
                "Ce prototype contient l'interface graphique et la sélection de fichier. "
                "Il ne modifie pas encore les données du jeu.")
        tk.Label(panel, text=text, bg=PANEL, fg=TEXT, justify="left",
                 font=("Segoe UI", 11), wraplength=820).pack(anchor="w", padx=22, pady=22)

    def _contact_tab(self, page):
        self._heading(page, "Nous contacter", "Les coordonnées officielles du projet seront ajoutées ici.")
        panel = self._panel(page)
        tk.Label(panel, text="Tu peux ajouter ici un lien Discord, une adresse e-mail ou une page de support.",
                 bg=PANEL, fg=MUTED, font=("Segoe UI", 10), wraplength=820).pack(anchor="w", padx=22, pady=22)

    def _credits_tab(self, page):
        self._heading(page, "Crédits")
        panel = self._panel(page)
        tk.Label(panel, text="Projet : RANDOM-YOKAI\nInterface : Python / Tkinter\n"
                 "Jeu d'origine : Yo-kai Watch 2 : Esprits Bouffis\n\n"
                 "Yo-kai Watch et ses éléments associés appartiennent à leurs ayants droit. "
                 "Ce projet est un outil de fan non officiel et n'est pas affilié à LEVEL-5 ou Nintendo.",
                 bg=PANEL, fg=TEXT, justify="left", font=("Segoe UI", 10),
                 wraplength=820).pack(anchor="w", padx=22, pady=22)

    def _choose_rom(self):
        path = filedialog.askopenfilename(
            title="Choisir ta ROM",
            filetypes=[("Fichiers de jeu 3DS", "*.3ds *.cia"), ("Tous les fichiers", "*.*")]
        )
        if path:
            self.rom_path = Path(path)
            self.file_label.config(text=str(self.rom_path), fg=TEXT)
            self.rom_label.config(text=self.rom_path.name, fg=TEXT)
            self._add_history(f"Fichier sélectionné : {self.rom_path.name}")

    def _add_history(self, message):
        stamp = datetime.now().strftime("%H:%M:%S")
        self.history.append(f"[{stamp}] {message}")
        if hasattr(self, "history_box"):
            self.history_box.insert("end", self.history[-1])
            self.history_box.see("end")

    def _not_ready(self):
        messagebox.showinfo(
            "Fonction en préparation",
            "Le moteur de randomisation n'est pas encore implémenté.\n"
            "Cette version sert de base pour l'interface."
        )

if __name__ == "__main__":
    app = RandomYoKaiApp()
    app.mainloop()
