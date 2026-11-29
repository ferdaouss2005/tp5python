
from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)


def main():
    try:
        articles = charger_csv("articles.csv")

        print("Articles importés avec succès :")
        for article in articles:
            print(article)

    except FichierIntrouvableException as e:
        print(f"Erreur : {e}")

    except LigneInvalideException as e:
        print(f"Erreur : {e}")

    except PrixNegatifException as e:
        print(f"Erreur : {e}")


if __name__ == "__main__":
    main()
