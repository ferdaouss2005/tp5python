
import unittest
import os

from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)


class TestCsv(unittest.TestCase):

    def setUp(self):
        self.fichier = "test_articles.csv"

    def tearDown(self):
        if os.path.exists(self.fichier):
            os.remove(self.fichier)

    def ecrire_csv(self, contenu):
        with open(self.fichier, "w", encoding="utf-8") as f:
            f.write(contenu)

    def test_csv_valide(self):
        self.ecrire_csv(
            "1;Clavier;150\n"
            "2;Souris;80\n"
            "3;Ecran;1200\n"
        )

        articles = charger_csv(self.fichier)
        self.assertEqual(len(articles), 3)

    def test_fichier_absent(self):
        with self.assertRaises(FichierIntrouvableException):
            charger_csv("fichier_inexistant.csv")

    def test_prix_texte(self):
        self.ecrire_csv("1;Clavier;abc\n")

        with self.assertRaises(LigneInvalideException):
            charger_csv(self.fichier)

    def test_prix_negatif(self):
        self.ecrire_csv("1;Clavier;-50\n")

        with self.assertRaises(PrixNegatifException):
            charger_csv(self.fichier)

    def test_nombre_colonnes(self):
        self.ecrire_csv("1;Clavier\n")

        with self.assertRaises(LigneInvalideException):
            charger_csv(self.fichier)


if __name__ == "__main__":
    unittest.main()
