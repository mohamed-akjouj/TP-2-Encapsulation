
from datetime import datetime


class CompteBancaire:

    compteur = 0

    def __init__(self, solde_initial=0.0):

        if solde_initial < 0:
            raise ValueError("Solde initial invalide.")

        CompteBancaire.compteur += 1

        self.identifiant = CompteBancaire.compteur
        self.__solde = solde_initial
        self._operations = []

    # Enregistrer une opération
    def enregistrer_operation(self, type_operation, montant):

        date = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        operation = {
            "date": date,
            "type": type_operation,
            "montant": montant,
            "solde": self.__solde
        }

        self._operations.append(operation)

    # Déposer de l'argent
    def deposer(self, montant):

        if montant > 0:
            self.__solde += montant

            self.enregistrer_operation("Dépôt", montant)

            print("Dépôt effectué.")
        else:
            print("Montant invalide.")

    # Retirer de l'argent
    def retirer(self, montant):

        if montant <= 0:
            print("Montant invalide.")

        elif montant > self.__solde:
            print("Fonds insuffisants.")

        else:
            self.__solde -= montant

            self.enregistrer_operation("Retrait", montant)

            print("Retrait effectué.")

    # Consulter le solde
    def get_solde(self):
        return self.__solde

    # Afficher le relevé
    def afficher_releve(self):

        print(f"\n--- Relevé du compte {self.identifiant} ---")

        for operation in self._operations:

            print(
                f"{operation['date']} | "
                f"{operation['type']} | "
                f"{operation['montant']} € | "
                f"Solde : {operation['solde']} €"
            )




class Client:

    def __init__(self, nom):

        self.nom = nom
        self.comptes = []

    # Ajouter un compte au client
    def ajouter_compte(self, compte):

        self.comptes.append(compte)

    # Afficher les informations du client
    def afficher(self):

        print(f"\nClient : {self.nom}")

        for compte in self.comptes:

            print(
                f"Compte N° {compte.identifiant} "
                f"| Solde : {compte.get_solde()} €"
            )




if __name__ == "__main__":

    # Création d'un client
    cli = Client("Yassir")

    # Création de deux comptes
    compte1 = CompteBancaire(1000)
    compte2 = CompteBancaire(500)

    # Association des comptes au client
    cli.ajouter_compte(compte1)
    cli.ajouter_compte(compte2)

    # Opérations sur le premier compte
    compte1.deposer(300)
    compte1.retirer(50)

    # Opérations sur le deuxième compte
    compte2.deposer(200)
    compte2.retirer(100)

    # Afficher les informations du client
    cli.afficher()

    # Afficher les relevés
    compte1.afficher_releve()
    compte2.afficher_releve()
