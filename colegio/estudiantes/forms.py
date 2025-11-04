# en estudiantes/forms.py
from django import forms
from .models import Estudiante

class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = ['nombre', 'edad', 'correo']

    # Validación 1: El nombre no puede contener números [cite: 15]
    def clean_nombre(self):
        nombre = self.cleaned_data.get('nombre')
        if any(char.isdigit() for char in nombre):
            raise forms.ValidationError("El nombre no puede contener números.")
        return nombre

    # Validación 2: La edad debe ser mayor o igual a 5 [cite: 16]
    def clean_edad(self):
        edad = self.cleaned_data.get('edad')
        if edad < 5:
            raise forms.ValidationError("La edad debe ser mayor o igual a 5 años.")
        return edad
    
    # Validación 3 (Correo) [cite: 17]
    # No necesitas un método clean_correo() porque 
    # EmailField() en el modelo ya se encarga de esto.