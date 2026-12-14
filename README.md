# CRUD Django - Gestion de bibliothèque

Application web CRUD réalisée avec **Python / Django** et une base **SQLite**.
Elle permet de gérer une liste de livres.

## Fonctionnalités (CRUD)

| Opération | Action | URL |
|---|---|---|
| **C**reate | Ajouter un livre | `/livre/ajouter/` |
| **R**ead | Voir la liste / le détail | `/` et `/livre/<id>/` |
| **U**pdate | Modifier un livre | `/livre/<id>/modifier/` |
| **D**elete | Supprimer un livre | `/livre/<id>/supprimer/` |

Un livre contient : titre, auteur, année, genre, disponibilité, date d'ajout.

## Rôles

| Rôle | Comment l'obtenir | Droits |
|---|---|---|
| **Admin** | `python manage.py createsuperuser` (ou `creer_admin.bat`) | Voir, ajouter, modifier, supprimer |
| **Utilisateur** | Page « Créer un compte » (`/inscription/`) | Voir seulement |

- Un visiteur non connecté est redirigé vers `/connexion/`.
- Si un utilisateur essaie d'ajouter, modifier ou supprimer, il reçoit une erreur **403 (accès refusé)**.
- Le contrôle est fait **côté serveur** (dans les vues), pas seulement en cachant les boutons.

## Installation

```bash
git clone <url-du-depot>
cd crud-django-livres
python -m venv venv
# Windows : venv\Scripts\activate   |   Linux/Mac : source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # crée le compte Admin
python manage.py runserver
```

Sous Windows : double-clic sur `lancer.bat`, et `creer_admin.bat` pour créer l'admin.

Ouvrir ensuite : http://127.0.0.1:8000/

Administration (optionnel) :
```bash
python manage.py createsuperuser
```
puis http://127.0.0.1:8000/admin/

## Tests

```bash
python manage.py test
```

## Structure

```
bibliotheque/     -> configuration du projet (settings, urls)
livres/
  models.py       -> modèle Livre (table SQLite)
  forms.py        -> formulaire basé sur le modèle
  views.py        -> vues CRUD (ListView, DetailView, CreateView, UpdateView, DeleteView)
  urls.py         -> routes de l'application
  templates/      -> pages HTML
```
