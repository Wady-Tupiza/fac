# facturacion/models.py

from django.db import models
from clientes.models import Cliente
from productos.models import Producto


class Factura(models.Model):
    ESTADOS = (
        ('borrador', 'Borrador'),
        ('emitida', 'Emitida'),
        ('enviada', 'Enviada al SRI'),
        ('autorizada', 'Autorizada'),
        ('rechazada', 'Rechazada'),
    )

    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    fecha = models.DateField(auto_now_add=True)

    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    iva = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    estado = models.CharField(max_length=20, choices=ESTADOS, default='borrador')

    clave_acceso = models.CharField(max_length=49, blank=True, null=True)

    def __str__(self):
        return f"Factura #{self.id}"


class DetalleFactura(models.Model):
    factura = models.ForeignKey(Factura, related_name='detalles', on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)

    cantidad = models.IntegerField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
