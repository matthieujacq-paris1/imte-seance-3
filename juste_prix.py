import random

def juste_prix(min_val=1, max_val=100, max_essais=None):
    """
    Jeu du Juste Prix.
    - min_val / max_val : bornes du nombre à deviner
    - max_essais : None = illimité, sinon nombre d'essais maximum
    """
    secret = random.randint(min_val, max_val)
    essais = 0

    print("🎯 Bienvenue dans le Juste Prix !")
    print(f"Je pense à un nombre entre {min_val} et {max_val}.")

    if max_essais is None:
        print("Tu as un nombre d'essais illimité.\n")
    else:
        print(f"Tu as {max_essais} essais maximum.\n")

    while True:
        # Vérifie la limite d'essais si elle existe
        if max_essais is not None and essais >= max_essais:
            print(f"❌ Perdu ! Le nombre était {secret}.")
            break

        # Saisie robuste
        saisie = input("👉 Ton prix : ").strip()

        # Option pour quitter
        if saisie.lower() in {"q", "quit", "exit"}:
            print(f"👋 Partie terminée. Le nombre était {secret}.")
            break

        # Vérifie que c'est un entier
        try:
            proposition = int(saisie)
        except ValueError:
            print("⚠️ Entre un nombre entier (ou 'q' pour quitter).")
            continue

        # Vérifie que c'est dans les bornes
        if not (min_val <= proposition <= max_val):
            print(f"⚠️ Reste entre {min_val} et {max_val}.")
            continue

        essais += 1

        # Comparaison
        if proposition < secret:
            print("📈 C'est plus !\n")
        elif proposition > secret:
            print("📉 C'est moins !\n")
        else:
            print(f"✅ Bravo ! Tu as trouvé en {essais} essai(s).")
            break


if __name__ == "__main__":
    # Exemples d'utilisation :
    # juste_prix()                      # 1 à 100, essais illimités
    # juste_prix(1, 1000)               # 1 à 1000, essais illimités
    # juste_prix(1, 100, max_essais=7)  # 7 essais max
    juste_prix(1, 100, max_essais=7)
