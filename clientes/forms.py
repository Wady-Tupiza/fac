# clientes/forms.py

from django import forms
from .models import Cliente


class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = '__all__'

        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'input'}),
            'cedula_ruc': forms.TextInput(attrs={'class': 'input'}),
            'direccion': forms.TextInput(attrs={'class': 'input'}),
            'email': forms.EmailInput(attrs={'class': 'input'}),
            'telefono': forms.TextInput(attrs={'class': 'input'}),
        }
