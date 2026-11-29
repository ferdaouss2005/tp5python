
class SoldeInsuffisantException(Exception):
    pass


class CompteBancaire:
    def __init__(self, nom, solde):
        self.nom = nom
        self.solde = solde

    def deposer(self, montant):
        if montant > 0:
            self.solde += montant

    def retirer(self, montant):
        if montant > self.solde:
            raise SoldeInsuffisantException(
                "Solde insuffisant pour ce retrait."
            )

        self.solde -= montant

    def afficher(self):
        print(f"Titulaire : {self.nom}")
        print(f"Solde : {self.solde} DH")


# Programme principal
compte = CompteBancaire("Alice", 100)

try:
    compte.retirer(150)
except SoldeInsuffisantException as e:
    print(f"Erreur : {e}")

compte.afficher()
