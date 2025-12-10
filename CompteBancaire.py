class CompteBancaire:
    def __init__(self):
        self._solde = 0  # Attribut protégé

    @property
    def solde(self):
        return self._solde

    def deposer(self, montant):
        """Ajoute un montant au solde."""
        if montant > 0:
            self._solde += montant
            print(f"✅ Dépôt de {montant}€. Nouveau solde : {self._solde}€")
        else:
            print("❌ Montant invalide")

    def retirer(self, montant):
        """Retire un montant du solde."""
        if montant <= 0:
            print("❌ Montant invalide")
        elif montant > self._solde:
            print(f"❌ Solde insuffisant (disponible: {self._solde}€)")
        else:
            self._solde -= montant
            print(f"✅ Retrait de {montant}€. Nouveau solde : {self._solde}€")

# Test
compte = CompteBancaire()
print(f"Solde initial : {compte.solde}€")  # 0€

compte.deposer(100)   # ✅ Dépôt de 100€
compte.retirer(30)    # ✅ Retrait de 30€
compte.retirer(100)   # ❌ Solde insuffisant

print(f"Solde final : {compte.solde}€")  # 70€

# compte.solde = 1000  # ❌ Erreur : pas de setter