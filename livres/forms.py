from django import forms
# Module des formulaires de Django.

from .models import Livre
# On importe notre modèle Livre.


class LivreForm(forms.ModelForm):
    # ModelForm = formulaire créé automatiquement à partir d'un modèle.
    # Il vérifie aussi les données (champ vide, nombre négatif, etc.).

    class Meta:
        model = Livre
        # Le formulaire est basé sur le modèle Livre.

        fields = ["titre", "auteur", "annee", "genre", "disponible"]
        # Les champs affichés dans le formulaire.
        # date_ajout n'y est pas : elle est remplie automatiquement.
