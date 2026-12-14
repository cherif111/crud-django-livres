from django.contrib.auth import login
# Fonction pour connecter un utilisateur.

from django.contrib.auth.forms import UserCreationForm
# Formulaire d'inscription fourni par Django (nom + mot de passe x2).

from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
# LoginRequiredMixin : oblige à être connecté.
# UserPassesTestMixin : oblige à réussir un test (ici : être admin).

from django.shortcuts import redirect, render
# redirect : envoyer vers une autre page. render : afficher un template HTML.

from django.urls import reverse_lazy
# Trouver l'adresse d'une page à partir de son nom (ex : "liste").

from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
# Vues génériques de Django : elles font déjà le travail du CRUD.

from .forms import LivreForm
from .models import Livre
# Notre formulaire et notre modèle.


# ===================== GESTION DES RÔLES =====================
# Admin       = utilisateur avec is_staff = True  -> CRUD complet
# Utilisateur = utilisateur normal                -> lecture seulement

class AdminRequisMixin(LoginRequiredMixin, UserPassesTestMixin):
    # Brique réutilisable : à ajouter sur les vues réservées à l'admin.

    def test_func(self):
        return self.request.user.is_staff
    # Test lancé à chaque requête.
    # True  -> accès autorisé.
    # False -> Django renvoie une erreur 403 (accès refusé).


# ===================== INSCRIPTION =====================
def inscription(request):
    # Vue sous forme de fonction. "request" = la requête envoyée par le navigateur.

    if request.method == "POST":
        # POST = l'utilisateur a envoyé le formulaire.

        form = UserCreationForm(request.POST)
        # On remplit le formulaire avec les données envoyées.

        if form.is_valid():
            # Django vérifie : nom libre, mots de passe identiques et assez forts.

            user = form.save()
            # On crée le compte. Le mot de passe est haché (jamais stocké en clair).
            # is_staff = False par défaut -> rôle Utilisateur.

            login(request, user)
            # On connecte directement le nouvel utilisateur.

            return redirect("liste")
            # On l'envoie vers la liste des livres.
    else:
        form = UserCreationForm()
        # GET = première visite : on affiche un formulaire vide.

    return render(request, "registration/inscription.html", {"form": form})
    # On affiche la page d'inscription avec le formulaire.


# ===================== CRUD =====================

# READ : liste de tous les livres (Admin + Utilisateur)
class LivreListView(LoginRequiredMixin, ListView):
    model = Livre
    # On affiche les objets du modèle Livre.
    template_name = "livres/liste.html"
    # Page HTML utilisée.
    context_object_name = "livres"
    # Nom de la variable dans le template : {% for livre in livres %}.
# LoginRequiredMixin : il faut être connecté, peu importe le rôle.


# READ : détail d'un livre (Admin + Utilisateur)
class LivreDetailView(LoginRequiredMixin, DetailView):
    model = Livre
    template_name = "livres/detail.html"
    context_object_name = "livre"
# DetailView récupère le livre grâce à l'identifiant dans l'adresse (pk).


# CREATE : ajouter un livre (Admin seulement)
class LivreCreateView(AdminRequisMixin, CreateView):
    model = Livre
    form_class = LivreForm
    # Formulaire utilisé.
    template_name = "livres/formulaire.html"
    success_url = reverse_lazy("liste")
    # Après l'enregistrement, retour à la liste.
# CreateView affiche le formulaire, vérifie les données et fait l'INSERT en base.


# UPDATE : modifier un livre (Admin seulement)
class LivreUpdateView(AdminRequisMixin, UpdateView):
    model = Livre
    form_class = LivreForm
    template_name = "livres/formulaire.html"
    success_url = reverse_lazy("liste")
# UpdateView affiche le formulaire déjà rempli et fait l'UPDATE en base.


# DELETE : supprimer un livre (Admin seulement)
class LivreDeleteView(AdminRequisMixin, DeleteView):
    model = Livre
    template_name = "livres/confirmer_suppression.html"
    success_url = reverse_lazy("liste")
# DeleteView demande une confirmation, puis fait le DELETE en base.
