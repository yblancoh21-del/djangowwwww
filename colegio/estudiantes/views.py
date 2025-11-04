# en estudiantes/views.py
from django.shortcuts import render, redirect
from .forms import EstudianteForm

def registro_estudiante(request):
    if request.method == 'POST':
        # 1. Si se envía el formulario (POST)
        form = EstudianteForm(request.POST)
        
        # 2. Django revisa las validaciones (clean_nombre, clean_edad, etc.)
        if form.is_valid():
            # 3. Si todo es válido, guarda en la BD
            form.save()
            # 4. Redirige a la página de éxito
            return redirect('exito')
    else:
        # 5. Si es la primera vez que se carga (GET), se muestra un form vacío
        form = EstudianteForm()

    # 6. Muestra la plantilla 'formulario.html' y le pasa el formulario
    # (ya sea el vacío o el que tiene errores)
    return render(request, 'estudiantes/formulario.html', {'form': form})


def pagina_exito(request):
    # Esta vista solo muestra la plantilla de éxito
    return render(request, 'estudiantes/exito.html')