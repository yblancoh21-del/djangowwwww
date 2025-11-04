# en colegio/urls.py

from django.contrib import admin
from django.urls import path, include
# 👇 1. Importa RedirectView
from django.views.generic import RedirectView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("estudiantes/", include("estudiantes.urls")),
    
    # 👇 2. Agrega esta línea para la redirección
    #    Esto hace que la URL raíz ('/') redirija a '/estudiantes/registro/'
    path("", RedirectView.as_view(url="/estudiantes/registro/", permanent=False)),
]