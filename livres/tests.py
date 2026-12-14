from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Livre


class LivreCRUDTest(TestCase):
    def setUp(self):
        self.livre = Livre.objects.create(titre="Le Petit Prince", auteur="Saint-Exupéry", annee=1943)
        self.admin = User.objects.create_user("admin", password="Test12345!", is_staff=True)
        self.utilisateur = User.objects.create_user("user", password="Test12345!")

    # --- Visiteur non connecté ---
    def test_visiteur_redirige_vers_connexion(self):
        r = self.client.get(reverse("liste"))
        self.assertRedirects(r, reverse("login") + "?next=/")

    # --- Rôle Admin : CRUD complet ---
    def test_admin_liste(self):
        self.client.force_login(self.admin)
        r = self.client.get(reverse("liste"))
        self.assertContains(r, "Le Petit Prince")
        self.assertContains(r, "Ajouter un livre")

    def test_admin_creer(self):
        self.client.force_login(self.admin)
        self.client.post(reverse("ajouter"), {"titre": "1984", "auteur": "Orwell", "annee": 1949, "genre": "roman", "disponible": True})
        self.assertTrue(Livre.objects.filter(titre="1984").exists())

    def test_admin_modifier(self):
        self.client.force_login(self.admin)
        self.client.post(reverse("modifier", args=[self.livre.pk]), {"titre": "Nouveau titre", "auteur": "X", "annee": 2000, "genre": "autre"})
        self.livre.refresh_from_db()
        self.assertEqual(self.livre.titre, "Nouveau titre")

    def test_admin_supprimer(self):
        self.client.force_login(self.admin)
        self.client.post(reverse("supprimer", args=[self.livre.pk]))
        self.assertFalse(Livre.objects.exists())

    # --- Rôle Utilisateur : lecture seule ---
    def test_utilisateur_peut_lire(self):
        self.client.force_login(self.utilisateur)
        r = self.client.get(reverse("liste"))
        self.assertContains(r, "Le Petit Prince")
        self.assertNotContains(r, "Ajouter un livre")

    def test_utilisateur_ne_peut_pas_creer(self):
        self.client.force_login(self.utilisateur)
        r = self.client.post(reverse("ajouter"), {"titre": "X", "auteur": "Y", "annee": 2000, "genre": "autre"})
        self.assertEqual(r.status_code, 403)
        self.assertFalse(Livre.objects.filter(titre="X").exists())

    def test_utilisateur_ne_peut_pas_supprimer(self):
        self.client.force_login(self.utilisateur)
        r = self.client.post(reverse("supprimer", args=[self.livre.pk]))
        self.assertEqual(r.status_code, 403)
        self.assertTrue(Livre.objects.exists())

    # --- Inscription : rôle Utilisateur par défaut ---
    def test_inscription_donne_role_utilisateur(self):
        self.client.post(reverse("inscription"), {"username": "nouveau", "password1": "MotDePasse123!", "password2": "MotDePasse123!"})
        self.assertFalse(User.objects.get(username="nouveau").is_staff)
