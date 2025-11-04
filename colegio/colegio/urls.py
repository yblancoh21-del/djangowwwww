"""
URL configuration for colegio project.
... (tus comentarios siguen aquí) ...
"""
from django.contrib import admin
# 👇 1. Agrega 'include' aquí
from django.urls import path, include 

urlpatterns = [
    path("admin/", admin.site.urls),
    
    # 👇 2. Agrega esta línea completa
    path("estudiantes/", include("estudiantes.urls")),
]