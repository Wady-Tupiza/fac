# clientes/models.py

from django.db import models

class Cliente(models.Model):
    nombre = models.CharField(max_length=255)
    cedula_ruc = models.CharField(max_length=13, unique=True)
    direccion = models.CharField(max_length=255, blank=True)
    email = models.EmailField()
    telefono = models.CharField(max_length=20, blank=True)
    creado = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre