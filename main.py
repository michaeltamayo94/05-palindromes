"""Vérification de palindromes — fonctions utilitaires et tests simples."""

import unicodedata

#### Fonction secondaire


def ispalindrome(p):
    """Retourne True si p est un palindrome (ignore casse, espaces et accents)."""
    if not isinstance(p, str):
        return False

    # normaliser et supprimer les accents
    s = unicodedata.normalize("NFD", p)
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")

    # mettre en minuscule et garder uniquement les caractères alphanumériques
    s = "".join(ch for ch in s.lower() if ch.isalnum())

    return s == s[::-1]

#### Fonction principale


def main():
    """Exemples d'appels pour vérifier ispalindrome()."""

    # vos appels à la fonction secondaire ici
    for s in [
        "radar",
        "kayak",
        "level",
        "rotor",
        "civique",
        "deifie",
        "été",
        "Ésope reste ici et se repose",
    ]:
        print(s, ispalindrome(s))


if __name__ == "__main__":
    main()
    