# en estudiantes/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # Damos nombre a las rutas para usarlas en el HTML (redirect y <a>)
    path('registro/', views.registro_estudiante, name='registro'),
    path('exito/', views.pagina_exito, name='exito'),
]