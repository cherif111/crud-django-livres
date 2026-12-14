from django.db import models
# On importe le module "models" de Django pour créer des tables.


class Livre(models.Model):
    # Classe Livre = table "livres_livre" dans la base SQLite.
    # Elle hérite de models.Model : Django sait que c'est une table.

    GENRES = [
        ("roman", "Roman"),
        ("science", "Science"),
        ("histoire", "Histoire"),
        ("informatique", "Informatique"),
        ("autre", "Autre"),
    ]
    # Liste des genres possibles.
    # À gauche : la valeur stockée en base. À droite : le texte affiché.

    titre = models.CharField(max_length=200)
    # Colonne texte, 200 caractères maximum.

    auteur = models.CharField(max_length=150)
    # Colonne texte, 150 caractères maximum.

    annee = models.PositiveIntegerField("Année de publication")
    # Colonne nombre entier positif. Le texte est le nom affiché dans le formulaire.

    genre = models.CharField(max_length=20, choices=GENRES, default="roman")
    # Colonne texte limitée à la liste GENRES (liste déroulante). "roman" par défaut.

    disponible = models.BooleanField(default=True)
    # Colonne vrai/faux (case à cocher). Disponible par défaut.

    date_ajout = models.DateTimeField(auto_now_add=True)
    # Colonne date et heure, remplie automatiquement à la création.

    class Meta:
        ordering = ["-date_ajout"]
    # Options de la table : trier par date d'ajout, du plus récent au plus ancien ("-").

    def __str__(self):
        return f"{self.titre} - {self.auteur}"
    # Texte qui représente un livre (utilisé par exemple dans l'admin Django).
