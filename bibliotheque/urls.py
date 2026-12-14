from django.contrib import admin
# Interface d'administration de Django.

from django.urls import include, path
# include() permet d'inclure les routes d'une application.

urlpatterns = [
    path("admin/", admin.site.urls),
    # "/admin/" -> interface d'administration de Django.

    path("", include("livres.urls")),
    # Toutes les autres adresses sont gérées par l'application "livres".
]
