
class CompteBancaire:

    def __init__(self, titulaire, solde_initial=0):
        self._titulaire = titulaire

        if solde_initial < 0:
            raise ValueError("Le solde initial ne peut pas être négatif.")

        self.__solde = solde_initial
        self._operations = []

    
    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            self._operations.append(f"Dépôt : +{montant} €")
            print("Dépôt effectué avec succès.")
        else:
            print("Montant invalide.")

    
    def retirer(self, montant):
        if montant <= 0:
            print("Le montant doit être positif.")
        elif montant > self.__solde:
            print("Fonds insuffisants.")
        else:
            self.__solde -= montant
            self._operations.append(f"Retrait : -{montant} €")
            print("Retrait effectué avec succès.")

    
    @property
    def solde(self):
        return self.__solde

   
    def afficher_operations(self):
        print("\nHistorique des opérations :")
        for operation in self._operations:
            print(operation)

    
    def __str__(self):
        return f"Titulaire : {self._titulaire}, Solde : {self.solde} €"



class CompteEpargne(CompteBancaire):

    def __init__(self, titulaire, solde_initial=0, taux_interet=0.03):
        super().__init__(titulaire, solde_initial)
        self.taux_interet = taux_interet

    def calculer_interet(self):
        interet = self.solde * self.taux_interet
        self.deposer(interet)
        print(f"Intérêt calculé : {interet:.2f} €")



if __name__ == "__main__":

    compte = CompteBancaire("Ali", 1000)

    compte.deposer(200)
    compte.retirer(150)

    print("\n", compte)
    print("Solde accessible :", compte.solde)

    compte.afficher_operations()

   
    try:
        compte.solde = 500
    except AttributeError as e:
        print("\nErreur :", e)

  
    print("\n--- Compte épargne ---")

    epargne = CompteEpargne("Ahmed", 5000, 0.05)
    epargne.calculer_interet()

    print(epargne)
