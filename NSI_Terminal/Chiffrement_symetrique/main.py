import decryptage
import encryptage


def main():
    try:
        print("\nSnackpy")
        print("Chiffrement et Déchiffrement")
        raison = input("\nRaison: ")
        if raison.lower() == "chiffrement":
            print("\nVotre phrase à chiffrer ?")
            phrase = input("Phrase : ")
            mdp = input("Mots de passe : ")
            if mdp.strip() == "" or phrase.strip() == "":
                raise ValueError("Contenu VIde !")
            message_chiffrer, mdp_chiffrer = encryptage.encrypt(phrase, mdp)
            print(
                f"Le message chiffrer : {message_chiffrer} et le mots de passe chiffrer : {mdp_chiffrer}"
            )
        elif raison.lower() == "déchiffrement":
            print("\nVotre phrase à déchiffre ?")
            phrase = input("Phrase : ")
            if phrase.strip() == "":
                raise ValueError("Contenu VIde !")
            print("Avez-vous le mots de passe en binaire ?")
            reponse = input("Oui ou Non : ")
            if reponse.lower() == "oui":
                mdp = input("Mots de passe : ")
                if mdp.strip() == "":
                    raise ValueError("Contenu VIde !")
                message_dechiffrer = decryptage.decrypt(phrase, mdp, binaire_key=True)
                if message_dechiffrer.strip() == "":
                    raise TypeError("La phrase n'est pas en binaire !")
                print(f"Le message déchiffrer : {message_dechiffrer}")
            elif reponse.lower() == "non":
                mdp = input("Mots de passe : ")
                if mdp.strip() == "":
                    raise ValueError("Contenu VIde !")
                message_dechiffrer = decryptage.decrypt(phrase, mdp)
                if message_dechiffrer.strip() == "":
                    raise TypeError("La phrase n'est pas en binaire !")
                print(f"Le message déchiffrer : {message_dechiffrer}")
            else:
                return "Vous avez choisi aucun, aurevoir"
        else:
            print("Votre choix doit etre soit Chiffrement ou Déchiffrement !!")
            return
    except ValueError as v:
        print(f"[ERROR] : {v}")
        raise
    except TypeError as t:
        print(f"[ERROR] : {t}")
        raise
    except IndexError as i:
        print(f"[ERROR] : {i}")
        raise


if __name__ == "__main__":
    while True:
        main()
