from django.contrib.auth import views as auth_views
# Vues de connexion et déconnexion fournies par Django.

from django.urls import path
# path() relie une adresse à une vue.

from . import views
# Nos vues (views.py).

urlpatterns = [
    # ----- CRUD -----
    path("", views.LivreListView.as_view(), name="liste"),
    # Page d'accueil "/" -> liste des livres.

    path("livre/<int:pk>/", views.LivreDetailView.as_view(), name="detail"),
    # "/livre/3/" -> détail du livre n°3. <int:pk> = identifiant du livre.

    path("livre/ajouter/", views.LivreCreateView.as_view(), name="ajouter"),
    # "/livre/ajouter/" -> formulaire d'ajout.

    path("livre/<int:pk>/modifier/", views.LivreUpdateView.as_view(), name="modifier"),
    # "/livre/3/modifier/" -> modifier le livre n°3.

    path("livre/<int:pk>/supprimer/", views.LivreDeleteView.as_view(), name="supprimer"),
    # "/livre/3/supprimer/" -> supprimer le livre n°3.

    # ----- Authentification -----
    path("connexion/", auth_views.LoginView.as_view(), name="login"),
    # Page de connexion (template : registration/login.html).

    path("deconnexion/", auth_views.LogoutView.as_view(), name="logout"),
    # Déconnexion (en POST pour la sécurité).

    path("inscription/", views.inscription, name="inscription"),
    # Page de création de compte.
]
# name="..." permet d'utiliser {% url 'liste' %} dans les templates.
# .as_view() transforme une classe en vue utilisable par Django.
