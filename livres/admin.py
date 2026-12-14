from django.contrib import admin
# Module de l'interface d'administration de Django (/admin/).

from .models import Livre
# Notre modèle.


@admin.register(Livre)
# On ajoute le modèle Livre dans l'interface /admin/.
class LivreAdmin(admin.ModelAdmin):
    list_display = ("titre", "auteur", "annee", "genre", "disponible")
    # Colonnes affichées dans la liste.

    list_filter = ("genre", "disponible")
    # Filtres sur le côté droit.

    search_fields = ("titre", "auteur")
    # Barre de recherche par titre ou auteur.
