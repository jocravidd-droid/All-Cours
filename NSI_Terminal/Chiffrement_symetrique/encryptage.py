import json
import os
import sys


def resource_path(relative_path):
    """Retourne le chemin absolu, compatible en développement et avec PyInstaller."""
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)


with open(resource_path("ascii_binaire.json"), "r", encoding="utf-8") as ascii_file:
    caracteres = json.load(ascii_file)


def verification_longeur(clee, message):
    nouvelle_clee = ""
    if len(clee) < len(message) or len(clee) > len(message):
        while len(nouvelle_clee) != len(message):
            if len(nouvelle_clee) > len(message):
                nouvelle_clee = nouvelle_clee[0 : (len(nouvelle_clee) - 1)]
            if len(nouvelle_clee) < len(message):
                nouvelle_clee += clee
        return nouvelle_clee
    else:
        return clee


def transfo(clee, message, bibliotheque, seulement_clee=False):
    transfo_clee = ""
    transfo_message = ""
    if seulement_clee:
        for c in clee:
            if c in bibliotheque:
                transfo_clee += str(bibliotheque[c])
            else:
                return f"Ajoute le dans le fichier .json : {c}"
        return transfo_clee
    else:
        for m in message:
            if m in bibliotheque:
                transfo_message += str(bibliotheque[m])
            else:
                return f"Ajoute le dans le fichier .json : {m}"
        for c in clee:
            if c in bibliotheque:
                transfo_clee += str(bibliotheque[c])
            else:
                return f"Ajoute le dans le fichier .json : {c}"
        return transfo_message, transfo_clee


def methode_xor(message, mdp):
    final = ""
    for mes, md in zip(message, mdp):
        if int(mes) == 0 and int(md) == 0 or int(mes) == 1 and int(md) == 1:
            final += "0"
        if int(mes) == 0 and int(md) == 1 or int(mes) == 1 and int(md) == 0:
            final += "1"
    return final


def encrypt(message, phrase_clee):
    try:
        if not isinstance(message, str) or not isinstance(phrase_clee, str):
            raise TypeError("La clée en chaine de caractére !")
        chaine_message = ""
        chaine_phraseclee = ""
        chaine_final = ""
        res = transfo(phrase_clee, message, caracteres)
        if isinstance(res, str):  # Si transfo renvoie "Ajoute le dans le fichier .json"
            return f"[ERROR] : {res}", ""
        chaine_message, chaine_phraseclee = res
        chaine_phraseclee = verification_longeur(chaine_phraseclee, chaine_message)
        chaine_final = methode_xor(chaine_message, chaine_phraseclee)
        return chaine_final, chaine_phraseclee
    except TypeError as e:
        return f"[ERROR] : {e}", ""


if __name__ == "__main__":
    x = encrypt("40ê²²ê²$$&fesfà(ç('-()))", "20")
    print(x)
