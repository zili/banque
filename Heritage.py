class Parent:
    """Classe parent avec 3 niveaux de visibilité."""

    def __init__(self):
        # PUBLIC : pas d'underscore
        self.public = "Je suis PUBLIC"

        # PROTÉGÉ : un underscore _
        self._protege = "Je suis PROTÉGÉ"
        # PRIVÉ : deux underscores __
        self.__prive = "Je suis PRIVÉ"

    def afficher_prive(self):
        """Méthode du parent pour accéder à l'attribut privé."""
        print(f"  Via méthode parent : {self.__prive}")


class Enfant(Parent):
    """Classe enfant qui teste l'accès aux attributs du parent."""

    def tester_acces(self):
        """Teste l'accès aux différents attributs."""

        print("🔍 TEST D'ACCÈS AUX ATTRIBUTS DU PARENT\n")
        print("=" * 50)

        # ═══════════════════════════════════════════════
        # 1. ATTRIBUT PUBLIC (pas d'underscore)
        # ═══════════════════════════════════════════════
        print("\n1️⃣  ATTRIBUT PUBLIC (self.public)")
        print("-" * 50)
        try:
            print(f"✅ Accès direct : {self.public}")
            print("✅ Résultat : ACCESSIBLE")
        except AttributeError as e:
            print(f"❌ Erreur : {e}")

        # ═══════════════════════════════════════════════
        # 2. ATTRIBUT PROTÉGÉ (un underscore)
        # ═══════════════════════════════════════════════
        print("\n2️⃣  ATTRIBUT PROTÉGÉ (self._protege)")
        print("-" * 50)
        try:
            print(f"✅ Accès direct : {self._protege}")
            print("✅ Résultat : ACCESSIBLE")
            print("💡 Note : Convention Python, mais pas de protection technique")
        except AttributeError as e:
            print(f"❌ Erreur : {e}")

        # ═══════════════════════════════════════════════
        # 3. ATTRIBUT PRIVÉ (deux underscores)
        # ═══════════════════════════════════════════════
        print("\n3️⃣  ATTRIBUT PRIVÉ (self.__prive)")
        print("-" * 50)
        try:
            # Tentative d'accès direct
            print(f"Accès direct : {self.__prive}")
            print("✅ Résultat : ACCESSIBLE")
        except AttributeError as e:
            print(f"❌ Accès direct : IMPOSSIBLE")
            print(f"   Erreur : {e}")

        # ═══════════════════════════════════════════════
        # 3.1 Accès via name mangling
        # ═══════════════════════════════════════════════
        print("\n   🔓 Contournement via name mangling:")
        try:
            # Python transforme __prive en _Parent__prive
            print(f"   ✅ Via self._Parent__prive : {self._Parent__prive}")
            print("   💡 Techniquement possible mais DÉCONSEILLÉ")
        except AttributeError as e:
            print(f"   ❌ Erreur : {e}")

        # ═══════════════════════════════════════════════
        # 3.2 Accès via méthode du parent
        # ═══════════════════════════════════════════════
        print("\n   📞 Via méthode du parent (RECOMMANDÉ):")
        self.afficher_prive()


# ═══════════════════════════════════════════════════════
# DÉMONSTRATION COMPLÈTE
# ═══════════════════════════════════════════════════════

print("╔" + "=" * 60 + "╗")
print("║" + " " * 10 + "VISIBILITÉ DES ATTRIBUTS EN HÉRITAGE" + " " * 13 + "║")
print("╚" + "=" * 60 + "╝\n")

# Création d'un objet enfant
enfant = Enfant()

# Test d'accès
enfant.tester_acces()

# ═══════════════════════════════════════════════════════
# TABLEAU RÉCAPITULATIF
# ═══════════════════════════════════════════════════════

print("\n\n" + "=" * 60)
print("📊 TABLEAU RÉCAPITULATIF")
print("=" * 60)

print("""
┌─────────────────┬──────────────┬────────────────────────────┐
│ TYPE            │ SYNTAXE      │ ACCÈS DEPUIS ENFANT        │
├─────────────────┼──────────────┼────────────────────────────┤
│ PUBLIC          │ self.attr    │ ✅ OUI - Accès direct      │
├─────────────────┼──────────────┼────────────────────────────┤
│ PROTÉGÉ         │ self._attr   │ ✅ OUI - Accès direct      │
│                 │              │    (convention, pas forcé) │
├─────────────────┼──────────────┼────────────────────────────┤
│ PRIVÉ           │ self.__attr  │ ❌ NON - Accès direct      │
│                 │              │ ⚠️  OUI - Via name mangling│
│                 │              │    (déconseillé)           │
│                 │              │ ✅ OUI - Via méthode parent│
└─────────────────┴──────────────┴────────────────────────────┘
""")

# ═══════════════════════════════════════════════════════
# EXEMPLE PRATIQUE RÉALISTE
# ═══════════════════════════════════════════════════════

print("\n" + "=" * 60)
print("💼 EXEMPLE PRATIQUE : Compte Bancaire")
print("=" * 60 + "\n")


class CompteBancaire:
    """Compte bancaire avec différents niveaux de protection."""

    def __init__(self, numero, titulaire, solde_initial):
        # PUBLIC - Tout le monde peut voir
        self.numero = numero
        self.titulaire = titulaire

        # PROTÉGÉ - Pour usage interne et classes enfants
        self._historique = []

        # PRIVÉ - Uniquement via méthodes du parent
        self.__solde = solde_initial
        self.__code_securite = "1234"

    def deposer(self, montant):
        """Méthode publique pour modifier le solde privé."""
        self.__solde += montant
        self._historique.append(f"Dépôt: +{montant}€")

    def get_solde(self):
        """Getter pour le solde privé."""
        return self.__solde


class CompteEpargne(CompteBancaire):
    """Compte épargne qui hérite de CompteBancaire."""

    def afficher_infos(self):
        """Affiche les informations accessibles."""
        print(f"📄 Informations du compte")
        print("-" * 40)

        # ✅ Accès aux attributs publics
        print(f"Numéro : {self.numero}")
        print(f"Titulaire : {self.titulaire}")

        # ✅ Accès aux attributs protégés
        print(f"Historique : {len(self._historique)} opération(s)")
        if self._historique:
            print(f"  Dernière : {self._historique[-1]}")

        # ✅ Accès au solde privé via méthode publique
        print(f"Solde : {self.get_solde()}€")

        # ❌ Impossible d'accéder directement au solde privé
        # print(f"Solde : {self.__solde}€")  # AttributeError !

        # ❌ Impossible d'accéder au code de sécurité
        # print(f"Code : {self.__code_securite}")  # AttributeError !

# Test du compte épargne
compte_epargne = CompteEpargne("EP001", "Alice Martin", 1000)
compte_epargne.deposer(500)
compte_epargne.deposer(200)

print()
compte_epargne.afficher_infos()

# ═══════════════════════════════════════════════════════
# RÈGLES D'OR
# ═══════════════════════════════════════════════════════

print("\n\n" + "=" * 60)
print("💡 RÈGLES D'OR")
print("=" * 60)

print("""
1️⃣  PUBLIC (self.attr)
   ├─ Quand ? Données destinées à être vues/modifiées par tous
   ├─ Exemple : numero de compte, nom du titulaire
   └─ Accès : ✅ Direct depuis partout

2️⃣  PROTÉGÉ (self._attr)
   ├─ Quand ? Données internes mais accessibles aux enfants
   ├─ Exemple : historique, cache, données de travail
   ├─ Convention : "Ne touchez pas sauf si vous savez ce que vous faites"
   └─ Accès : ✅ Direct depuis enfants (mais c'est une convention)

3️⃣  PRIVÉ (self.__attr)
   ├─ Quand ? Données sensibles ou implémentation interne
   ├─ Exemple : solde bancaire, mot de passe, clés secrètes
   ├─ Name mangling : __attr devient _ClassName__attr
   └─ Accès : ❌ Direct impossible, ✅ via méthodes publiques du parent
""")

print("\n" + "=" * 60)
print("⚠️  IMPORTANT")
print("=" * 60)
print("""
Python fait confiance aux développeurs :
├─ _ (protégé) = "S'il vous plaît, ne touchez pas"
└─ __ (privé) = "Vraiment, utilisez les méthodes publiques"

Mais rien n'est VRAIMENT privé en Python !
C'est une CONVENTION, pas une protection absolue.
""")