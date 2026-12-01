import os
import sys
from datetime import datetime
from tkinter import filedialog
import customtkinter as ctk
from PIL import Image, ImageTk
from decryptage import decrypt
from encryptage import encrypt

ctk.set_appearance_mode("dark")

# Palette inspirée de macOS Dark Mode + Apple System Green
FOND_APP = "#060a0f"
CARTE_BG = "#0f141a"
CHAMP_BG = "#161b24"
BORDURE_SUBTILE = "#232b38"
VERT_APPLE = "#30d158"
VERT_HOVER = "#3ae364"
BLEU_APPLE = "#0a84ff"
BLEU_HOVER = "#409cff"
ROUGE_APPLE = "#ff453a"
TEXTE_TITRE = "#f5f5f7"
TEXTE_SECONDAIRE = "#86868b"

UI_FONT = "DejaVu Sans"
MONO_FONT = "DejaVu Sans Mono"


def resource_path(relative_path):
    """Retourne le chemin absolu, compatible en développement et avec PyInstaller."""
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)


def trouver_fichier(nom_base):
    for ext in ("", ".png", ".jpeg", ".jpg"):
        chemin = resource_path(nom_base + ext)
        if os.path.exists(chemin):
            return chemin
    return resource_path(nom_base + ".png")


def configurer_fenetre(fenetre, titre="PyCrypt"):
    fenetre.title(titre)
    fenetre.configure(fg_color=FOND_APP)
    fenetre.geometry(f"{fenetre.winfo_screenwidth()}x{fenetre.winfo_screenheight()}")
    try:
        chemin_logo = trouver_fichier("logo")
        if os.path.exists(chemin_logo):
            icone = ImageTk.PhotoImage(Image.open(chemin_logo))
            fenetre.iconphoto(False, icone)
            fenetre._icone_ref = icone
    except Exception:
        pass


def appliquer_fond(fenetre, nom_image):
    chemin = trouver_fichier(nom_image)
    if os.path.exists(chemin):
        largeur = fenetre.winfo_screenwidth()
        hauteur = fenetre.winfo_screenheight()
        img = Image.open(chemin)
        photo = ctk.CTkImage(light_image=img, dark_image=img, size=(largeur, hauteur))
        label_fond = ctk.CTkLabel(fenetre, text="", image=photo)
        label_fond.place(x=0, y=0, relwidth=1, relheight=1)


def afficher_logo_widget(parent, taille=68, pady=(28, 10)):
    chemin = trouver_fichier("logo")
    if os.path.exists(chemin):
        img = Image.open(chemin)
        logo_ctk = ctk.CTkImage(light_image=img, dark_image=img, size=(taille, taille))
        lbl = ctk.CTkLabel(parent, text="", image=logo_ctk, anchor="center")
        lbl.pack(pady=pady)


def centrer_textbox(textbox):
    textbox._textbox.tag_configure("center", justify="center")
    textbox._textbox.tag_add("center", "1.0", "end")


def ecran_chargement():
    root = ctk.CTk()
    configurer_fenetre(root, "PyCrypt")
    appliquer_fond(root, "fond_chargement")

    carte = ctk.CTkFrame(
        root,
        fg_color=CARTE_BG,
        bg_color=FOND_APP,
        corner_radius=18,
        border_width=1,
        border_color=BORDURE_SUBTILE,
    )
    carte.pack(expand=True)

    afficher_logo_widget(carte, taille=64, pady=(32, 10))

    ctk.CTkLabel(
        carte, text="PyCrypt", font=(UI_FONT, 24, "bold"), text_color=TEXTE_TITRE
    ).pack(padx=70, pady=(0, 4))

    ctk.CTkLabel(
        carte,
        text="Déverrouillage du moteur cryptographique...",
        font=(UI_FONT, 12),
        text_color=TEXTE_SECONDAIRE,
    ).pack(padx=70, pady=(0, 22))

    barre = ctk.CTkProgressBar(
        carte,
        width=280,
        height=6,
        corner_radius=3,
        fg_color=CHAMP_BG,
        progress_color=VERT_APPLE,
        mode="indeterminate",
    )
    barre.pack(padx=70, pady=(0, 36))
    barre.start()

    def fermer():
        barre.stop()
        root.destroy()

    root.after(2200, fermer)
    root.mainloop()


def ecran_compte_inconnu():
    root = ctk.CTk()
    configurer_fenetre(root, "PyCrypt — Accès refusé")
    appliquer_fond(root, "fond_connexion")
    reessayer = False

    carte = ctk.CTkFrame(
        root,
        fg_color=CARTE_BG,
        bg_color=FOND_APP,
        corner_radius=18,
        border_width=1,
        border_color=BORDURE_SUBTILE,
    )
    carte.pack(expand=True)

    badge = ctk.CTkLabel(
        carte,
        text="ACCÈS REFUSÉ",
        font=(UI_FONT, 11, "bold"),
        text_color=ROUGE_APPLE,
        fg_color="#2a1618",
        corner_radius=8,
        width=120,
        height=26,
    )
    badge.pack(pady=(32, 12))

    ctk.CTkLabel(
        carte, text="Compte inconnu", font=(UI_FONT, 22, "bold"), text_color=TEXTE_TITRE
    ).pack(padx=60)

    ctk.CTkLabel(
        carte,
        text="La session a été fermée sans authentification valide.",
        font=(UI_FONT, 12),
        text_color=TEXTE_SECONDAIRE,
    ).pack(padx=60, pady=(6, 26))

    btn_row = ctk.CTkFrame(carte, fg_color="transparent")
    btn_row.pack(pady=(0, 32), padx=45)

    def relancer():
        nonlocal reessayer
        reessayer = True
        root.after(100, root.destroy)

    ctk.CTkButton(
        btn_row,
        text="Réessayer",
        command=relancer,
        corner_radius=10,
        height=38,
        width=130,
        fg_color=VERT_APPLE,
        hover_color=VERT_HOVER,
        text_color="#0a0c0e",
        font=(UI_FONT, 13, "bold"),
    ).pack(side="left", padx=6)

    ctk.CTkButton(
        btn_row,
        text="Quitter",
        command=lambda: root.after(100, root.destroy),
        corner_radius=10,
        height=38,
        width=130,
        fg_color=CHAMP_BG,
        hover_color="#2c2f3a",
        text_color=TEXTE_TITRE,
        font=(UI_FONT, 13),
    ).pack(side="left", padx=6)

    root.mainloop()
    return reessayer


def connection():
    root = ctk.CTk()
    configurer_fenetre(root, "PyCrypt — Connexion")
    appliquer_fond(root, "fond_connexion")
    est_connecte = False

    carte = ctk.CTkFrame(
        root,
        fg_color=CARTE_BG,
        bg_color=FOND_APP,
        corner_radius=20,
        border_width=1,
        border_color=BORDURE_SUBTILE,
    )
    carte.pack(expand=True)

    afficher_logo_widget(carte, taille=68, pady=(32, 10))

    ctk.CTkLabel(
        carte, text="PyCrypt", font=(UI_FONT, 26, "bold"), text_color=TEXTE_TITRE
    ).pack(pady=(0, 2))

    ctk.CTkLabel(
        carte,
        text="Connectez-vous pour accéder au coffre",
        font=(UI_FONT, 12),
        text_color=TEXTE_SECONDAIRE,
    ).pack(pady=(0, 24), padx=55)

    entre_user = ctk.CTkEntry(
        carte,
        width=300,
        height=42,
        corner_radius=11,
        fg_color=CHAMP_BG,
        bg_color=CARTE_BG,
        border_width=1,
        border_color=BORDURE_SUBTILE,
        font=(UI_FONT, 13),
        justify="center",
        placeholder_text="Identifiant",
    )
    entre_user.pack(padx=45, pady=6)

    entre_mdp = ctk.CTkEntry(
        carte,
        show="•",
        width=300,
        height=42,
        corner_radius=11,
        fg_color=CHAMP_BG,
        bg_color=CARTE_BG,
        border_width=1,
        border_color=BORDURE_SUBTILE,
        font=(UI_FONT, 13),
        justify="center",
        placeholder_text="Mot de passe",
    )
    entre_mdp.pack(padx=45, pady=6)

    label_info = ctk.CTkLabel(
        carte, text="", font=(UI_FONT, 12), text_color=ROUGE_APPLE
    )
    label_info.pack(pady=(6, 0))

    def registre(event=None):
        nonlocal est_connecte
        u = entre_user.get().strip()
        m = entre_mdp.get().strip()

        entre_user.configure(border_color=BORDURE_SUBTILE)
        entre_mdp.configure(border_color=BORDURE_SUBTILE)

        if not u:
            entre_user.configure(border_color=ROUGE_APPLE)
            label_info.configure(text="Veuillez saisir votre identifiant")
        elif not m:
            entre_mdp.configure(border_color=ROUGE_APPLE)
            label_info.configure(text="Veuillez saisir votre mot de passe")
        elif u.lower() == "king" and m.lower() == "mikzto":
            est_connecte = True
            root.after(120, root.destroy)
        else:
            entre_user.configure(border_color=ROUGE_APPLE)
            entre_mdp.configure(border_color=ROUGE_APPLE)
            label_info.configure(text="Identifiant ou mot de passe incorrect")

    root.bind("<Return>", registre)

    ctk.CTkButton(
        carte,
        text="Continuer",
        command=registre,
        corner_radius=11,
        height=42,
        width=300,
        font=(UI_FONT, 14, "bold"),
        fg_color=VERT_APPLE,
        hover_color=VERT_HOVER,
        text_color="#0a0c0e",
    ).pack(padx=45, pady=(14, 36))

    root.mainloop()
    return est_connecte


def main():
    while not connection():
        if not ecran_compte_inconnu():
            return

    ecran_chargement()
    root = ctk.CTk()
    configurer_fenetre(root, "PyCrypt")
    appliquer_fond(root, "fond_main")

    # Conteneur principal centré
    app = ctk.CTkFrame(
        root,
        fg_color=CARTE_BG,
        bg_color=FOND_APP,
        corner_radius=22,
        border_width=1,
        border_color=BORDURE_SUBTILE,
    )
    app.pack(expand=True, padx=60, pady=35)

    # --- BARRE LATÉRALE ---
    sidebar = ctk.CTkFrame(
        app, width=225, fg_color="#0b0f14", bg_color=CARTE_BG, corner_radius=16
    )
    sidebar.pack(side="left", fill="y", padx=(14, 0), pady=14)
    sidebar.pack_propagate(False)

    # En-tête Sidebar avec Logo centré + Titre
    brand_box = ctk.CTkFrame(sidebar, fg_color="transparent")
    brand_box.pack(fill="x", pady=(22, 18))

    afficher_logo_widget(brand_box, taille=62, pady=(0, 8))

    ctk.CTkLabel(
        brand_box,
        text="PyCrypt",
        font=(UI_FONT, 21, "bold"),
        text_color=TEXTE_TITRE,
        anchor="center",
    ).pack(fill="x")

    ctk.CTkLabel(
        brand_box,
        text="Chiffrement symétrique",
        font=(UI_FONT, 11),
        text_color=TEXTE_SECONDAIRE,
        anchor="center",
    ).pack(fill="x", pady=(2, 0))

    # Pastille de statut session
    pill_session = ctk.CTkFrame(
        sidebar, fg_color="#122419", bg_color="#0b0f14", corner_radius=10
    )
    pill_session.pack(fill="x", padx=18, pady=4)
    ctk.CTkLabel(
        pill_session,
        text="●  Session active (king)",
        font=(UI_FONT, 11, "bold"),
        text_color=VERT_APPLE,
    ).pack(padx=12, pady=8, anchor="w")

    # Raccourcis fichiers
    ctk.CTkLabel(
        sidebar,
        text="FICHIERS",
        font=(UI_FONT, 10, "bold"),
        text_color=TEXTE_SECONDAIRE,
    ).pack(anchor="w", padx=22, pady=(20, 6))

    def importer_fichier():
        chemin = filedialog.askopenfilename(
            filetypes=[("Fichier texte", "*.txt"), ("Tous les fichiers", "*.*")],
            title="Importer un message (.txt)",
        )
        if chemin:
            with open(chemin, "r", encoding="utf-8") as f:
                contenu = f.read().strip()
            zone_phrase.delete("1.0", "end")
            zone_phrase.insert("1.0", contenu)
            centrer_textbox(zone_phrase)
            maj_compteur()
            notifier("Fichier importé dans la zone de saisie", VERT_APPLE)

    ctk.CTkButton(
        sidebar,
        text="Importer un .txt",
        command=importer_fichier,
        corner_radius=10,
        height=36,
        fg_color=CHAMP_BG,
        bg_color="#0b0f14",
        hover_color="#232b38",
        text_color=TEXTE_TITRE,
        font=(UI_FONT, 12),
        anchor="w",
    ).pack(fill="x", padx=18, pady=4)

    def tout_effacer():
        nonlocal texte_a_copier, contenu_a_sauvegarder
        zone_phrase.delete("1.0", "end")
        entre_mdp.delete(0, "end")
        zone_resultat.delete("1.0", "end")
        texte_a_copier = ""
        contenu_a_sauvegarder = ""
        maj_compteur()
        notifier("Champs réinitialisés", TEXTE_SECONDAIRE)

    ctk.CTkButton(
        sidebar,
        text="Tout effacer",
        command=tout_effacer,
        corner_radius=10,
        height=36,
        fg_color=CHAMP_BG,
        bg_color="#0b0f14",
        hover_color="#232b38",
        text_color=TEXTE_TITRE,
        font=(UI_FONT, 12),
        anchor="w",
    ).pack(fill="x", padx=18, pady=4)

    ctk.CTkButton(
        sidebar,
        text="Verrouiller & Quitter",
        command=lambda: root.after(100, root.destroy),
        corner_radius=10,
        height=36,
        fg_color="#241417",
        bg_color="#0b0f14",
        hover_color=ROUGE_APPLE,
        text_color=ROUGE_APPLE,
        font=(UI_FONT, 12, "bold"),
    ).pack(side="bottom", fill="x", padx=18, pady=18)

    # --- ESPACE DE TRAVAIL PRINCIPAL ---
    workspace = ctk.CTkFrame(app, fg_color="transparent")
    workspace.pack(side="left", fill="both", expand=True, padx=32, pady=24)

    top_bar = ctk.CTkFrame(workspace, fg_color="transparent")
    top_bar.pack(fill="x", pady=(0, 18))

    ctk.CTkLabel(
        top_bar,
        text="Console cryptographique",
        font=(UI_FONT, 20, "bold"),
        text_color=TEXTE_TITRE,
    ).pack(side="left")

    pill_notif = ctk.CTkLabel(
        top_bar,
        text="Prêt",
        font=(UI_FONT, 11, "bold"),
        text_color=TEXTE_SECONDAIRE,
        fg_color=CHAMP_BG,
        corner_radius=10,
        padx=14,
        height=28,
    )
    pill_notif.pack(side="right")

    def notifier(message, couleur=VERT_APPLE):
        pill_notif.configure(text=message, text_color=couleur)

    # 1. Zone Message
    header_msg = ctk.CTkFrame(workspace, fg_color="transparent")
    header_msg.pack(fill="x")
    ctk.CTkLabel(
        header_msg,
        text="Message ou suite binaire",
        font=(UI_FONT, 12, "bold"),
        text_color=TEXTE_TITRE,
    ).pack(side="left")

    lbl_compteur = ctk.CTkLabel(
        header_msg,
        text="0 car. • 0 bits",
        font=(MONO_FONT, 11),
        text_color=TEXTE_SECONDAIRE,
    )
    lbl_compteur.pack(side="right")

    zone_phrase = ctk.CTkTextbox(
        workspace,
        width=540,
        height=95,
        corner_radius=12,
        fg_color=CHAMP_BG,
        bg_color=CARTE_BG,
        border_width=1,
        border_color=BORDURE_SUBTILE,
        font=(MONO_FONT, 13),
        text_color=TEXTE_TITRE,
    )
    zone_phrase.pack(fill="x", pady=(6, 14))
    centrer_textbox(zone_phrase)

    def maj_compteur(event=None):
        centrer_textbox(zone_phrase)
        txt = zone_phrase.get("1.0", "end").strip()
        nb_car = len(txt)
        nb_bits = nb_car if set(txt).issubset({"0", "1"}) and nb_car > 0 else nb_car * 8
        lbl_compteur.configure(text=f"{nb_car} car. • {nb_bits} bits")

    zone_phrase.bind("<KeyRelease>", maj_compteur)

    # 2. Zone Clé + Option binaire
    header_cle = ctk.CTkFrame(workspace, fg_color="transparent")
    header_cle.pack(fill="x")
    ctk.CTkLabel(
        header_cle,
        text="Clé secrète",
        font=(UI_FONT, 12, "bold"),
        text_color=TEXTE_TITRE,
    ).pack(side="left")

    var_binaire = ctk.BooleanVar(value=False)
    ctk.CTkCheckBox(
        header_cle,
        text="Clé déjà en binaire",
        variable=var_binaire,
        font=(UI_FONT, 11),
        text_color=TEXTE_SECONDAIRE,
        fg_color=VERT_APPLE,
        hover_color=VERT_HOVER,
        checkmark_color="#0a0c0e",
        corner_radius=6,
        border_width=1,
        border_color=BORDURE_SUBTILE,
        checkbox_width=18,
        checkbox_height=18,
    ).pack(side="right")

    mdp_row = ctk.CTkFrame(workspace, fg_color="transparent")
    mdp_row.pack(fill="x", pady=(6, 14))

    entre_mdp = ctk.CTkEntry(
        mdp_row,
        show="•",
        height=40,
        corner_radius=11,
        fg_color=CHAMP_BG,
        bg_color=CARTE_BG,
        border_width=1,
        border_color=BORDURE_SUBTILE,
        font=(MONO_FONT, 13),
        justify="center",
        placeholder_text="Saisissez votre clé...",
    )
    entre_mdp.pack(side="left", fill="x", expand=True)

    mdp_visible = False

    def basculer_mdp():
        nonlocal mdp_visible
        mdp_visible = not mdp_visible
        entre_mdp.configure(show="" if mdp_visible else "•")
        btn_oeil.configure(text="Masquer" if mdp_visible else "Afficher")

    btn_oeil = ctk.CTkButton(
        mdp_row,
        text="Afficher",
        width=88,
        height=40,
        corner_radius=11,
        fg_color=CHAMP_BG,
        bg_color=CARTE_BG,
        hover_color="#232b38",
        text_color=TEXTE_TITRE,
        font=(UI_FONT, 12),
        command=basculer_mdp,
    )
    btn_oeil.pack(side="left", padx=(8, 0))

    # 3. Zone Résultat
    ctk.CTkLabel(
        workspace, text="Résultat", font=(UI_FONT, 12, "bold"), text_color=TEXTE_TITRE
    ).pack(anchor="w")

    zone_resultat = ctk.CTkTextbox(
        workspace,
        width=540,
        height=95,
        corner_radius=12,
        fg_color="#0a0e13",
        bg_color=CARTE_BG,
        border_width=1,
        border_color=BORDURE_SUBTILE,
        font=(MONO_FONT, 13),
        text_color=VERT_APPLE,
    )
    zone_resultat.pack(fill="x", pady=(6, 18))
    centrer_textbox(zone_resultat)

    texte_a_copier = ""
    contenu_a_sauvegarder = ""

    def afficher_sortie(texte, couleur=VERT_APPLE):
        zone_resultat.configure(text_color=couleur)
        zone_resultat.delete("1.0", "end")
        zone_resultat.insert("1.0", texte)
        centrer_textbox(zone_resultat)

    def action_encrypter():
        nonlocal texte_a_copier, contenu_a_sauvegarder
        phrase = zone_phrase.get("1.0", "end").strip()
        mdp = entre_mdp.get().strip()
        if not phrase or not mdp:
            notifier("Message et clé requis", ROUGE_APPLE)
            return
        mes, cle = encrypt(phrase, mdp)
        if str(mes).startswith("[ERROR]"):
            afficher_sortie(str(mes), ROUGE_APPLE)
            notifier("Erreur de chiffrement", ROUGE_APPLE)
            return
        date_h = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        texte_a_copier = f"{mes} | Clé : {cle}"
        contenu_a_sauvegarder = f"=== PYCRYPT - ENCRYPTAGE ({date_h}) === Message crypté : {mes} Clé : {cle} "
        afficher_sortie(f"Message crypté : {mes} Clé binaire : {cle}", VERT_APPLE)
        notifier("Chiffrement réussi", VERT_APPLE)

    def action_decrypter():
        nonlocal texte_a_copier, contenu_a_sauvegarder
        phrase = zone_phrase.get("1.0", "end").strip()
        mdp = entre_mdp.get().strip()
        if not phrase or not mdp:
            notifier("Message et clé requis", ROUGE_APPLE)
            return
        d = decrypt(phrase, mdp, binaire_key=var_binaire.get())
        if not d or str(d).startswith("[ERROR]"):
            afficher_sortie(str(d) if d else "Échec du décryptage.", ROUGE_APPLE)
            notifier("Erreur de déchiffrement", ROUGE_APPLE)
            return
        date_h = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        texte_a_copier = str(d)
        contenu_a_sauvegarder = (
            f"=== PYCRYPT - DÉCRYPTAGE ({date_h}) === Message décrypté : {d}"
        )
        afficher_sortie(str(d), VERT_APPLE)
        notifier("Déchiffrement réussi", VERT_APPLE)

    def copier_resultat():
        if not texte_a_copier:
            notifier("Rien à copier", ROUGE_APPLE)
            return
        root.clipboard_clear()
        root.clipboard_append(texte_a_copier)
        root.update()
        notifier("Copié dans le presse-papiers", BLEU_APPLE)

    def enregistrer_resultat():
        if not contenu_a_sauvegarder:
            notifier("Rien à exporter", ROUGE_APPLE)
            return
        chemin = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Fichier texte", "*.txt")],
            title="Exporter le résultat PyCrypt",
            initialfile="resultat_pycrypt.txt",
        )
        if chemin:
            with open(chemin, "w", encoding="utf-8") as f:
                f.write(contenu_a_sauvegarder)
            notifier("Fichier .txt exporté", BLEU_APPLE)

    # Barre d'actions arrondie
    barre = ctk.CTkFrame(workspace, fg_color="transparent")
    barre.pack(fill="x")

    ctk.CTkButton(
        barre,
        text="Encrypter",
        command=action_encrypter,
        corner_radius=11,
        height=40,
        width=135,
        fg_color=VERT_APPLE,
        hover_color=VERT_HOVER,
        text_color="#0a0c0e",
        font=(UI_FONT, 13, "bold"),
    ).pack(side="left", padx=(0, 8))

    ctk.CTkButton(
        barre,
        text="Décrypter",
        command=action_decrypter,
        corner_radius=11,
        height=40,
        width=135,
        fg_color=BLEU_APPLE,
        hover_color=BLEU_HOVER,
        text_color="#ffffff",
        font=(UI_FONT, 13, "bold"),
    ).pack(side="left", padx=8)

    ctk.CTkButton(
        barre,
        text="Copier",
        command=copier_resultat,
        corner_radius=11,
        height=40,
        width=110,
        fg_color=CHAMP_BG,
        bg_color=CARTE_BG,
        hover_color="#232b38",
        text_color=TEXTE_TITRE,
        font=(UI_FONT, 13),
    ).pack(side="left", padx=8)

    ctk.CTkButton(
        barre,
        text="Exporter .txt",
        command=enregistrer_resultat,
        corner_radius=11,
        height=40,
        width=130,
        fg_color=CHAMP_BG,
        bg_color=CARTE_BG,
        hover_color="#232b38",
        text_color=TEXTE_TITRE,
        font=(UI_FONT, 13),
    ).pack(side="left", padx=(8, 0))

    root.mainloop()


if __name__ == "__main__":
    main()
