import json

from encryptage import methode_xor, transfo, verification_longeur
import os
import sys


def resource_path(relative_path):
    """Retourne le chemin absolu, compatible en développement et avec PyInstaller."""
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)


with open(resource_path("ascii_binaire.json"), "r", encoding="utf-8") as ascii_file:
    caracteres = json.load(ascii_file)


def decrypt(message_crypter, clee_cryptage, binaire_key=False):
    try:
        if not isinstance(clee_cryptage, str) or not isinstance(message_crypter, str):
            raise TypeError("La clée n'est pas en chaine de caractére")
        chaine_final = ""
        if binaire_key:
            print("Soyez sur de la clée !!")
            chaine_decryptage = clee_cryptage
        else:
            chaine_decryptage = ""
            chaine_decryptage = transfo(
                clee=clee_cryptage,
                message=message_crypter,
                bibliotheque=caracteres,
                seulement_clee=True,
            )
            if chaine_decryptage.startswith("Ajoute le"):
                return f"[ERROR] : {chaine_decryptage}"
            chaine_decryptage = verification_longeur(
                clee=chaine_decryptage, message=message_crypter
            )
        chaine_final = methode_xor(message=message_crypter, mdp=chaine_decryptage)
        chaine_recherche = list(chaine_final)
        recherche = ""
        phrase = ""
        while len(chaine_recherche) != 0:
            for _ in range(8):
                recherche += chaine_recherche.pop(0)
            for key, value in caracteres.items():
                if value == recherche:
                    phrase += key
            recherche = ""
        return phrase
    except IndexError:
        return "[ERROR] : Problème avec la longueur de la clé"
    except TypeError as e:
        return f"[ERROR] : {e}"


if __name__ == "__main__":
    d = decrypt("0000011000000000", "20")
    print(d)
