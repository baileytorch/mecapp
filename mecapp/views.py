from django.shortcuts import render
from rest_framework import viewsets
from .serializers import (
    TipoDireccionSerializer,
    ComunaSerializer,
    DireccionSerializer,
    TallerSerializer,
    TipoMecanicoSerializer,
    MecanicoSerializer,
    MecanicoTallerSerializer,
    ClienteSerializer,
    CombustibleSerializer,
    MarcaSerializer,
    ModeloSerializer,
    TipoVehiculoSerializer,
    VehiculoSerializer,
    VehiculoClienteSerializer,
    EstadoReparacionSerializer,
    ReparacionSerializer,
    DetalleReparacionSerializer,
    ProveedorSerializer,
    RepuestoSerializer,
    RepuestoProveedorSerializer,
    RepuestoReparacionSerializer,
    FacturacionSerializer,
)
from .models import (
    TipoDireccion,
    Comuna,
    Direccion,
    Taller,
    TipoMecanico,
    Mecanico,
    MecanicoTaller,
    Cliente,
    Combustible,
    Marca,
    Modelo,
    TipoVehiculo,
    Vehiculo,
    VehiculoCliente,
    EstadoReparacion,
    Reparacion,
    DetalleReparacion,
    Proveedor,
    Repuesto,
    RepuestoProveedor,
    RepuestoReparacion,
    Facturacion,
)


# Create your views here.
class TipoDireccionViewSet(viewsets.ModelViewSet):
    queryset = TipoDireccion.objects.all()
    serializer_class = TipoDireccionSerializer


class ComunaViewSet(viewsets.ModelViewSet):
    queryset = Comuna.objects.all()
    serializer_class = ComunaSerializer


class DireccionViewSet(viewsets.ModelViewSet):
    queryset = Direccion.objects.all()
    serializer_class = DireccionSerializer


class TallerViewSet(viewsets.ModelViewSet):
    queryset = Taller.objects.all()
    serializer_class = TallerSerializer


class TipoMecanicoViewSet(viewsets.ModelViewSet):
    queryset = TipoMecanico.objects.all()
    serializer_class = TipoMecanicoSerializer


class MecanicoViewSet(viewsets.ModelViewSet):
    queryset = Mecanico.objects.all()
    serializer_class = MecanicoSerializer


class MecanicoTallerViewSet(viewsets.ModelViewSet):
    queryset = MecanicoTaller.objects.all()
    serializer_class = MecanicoTallerSerializer


class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer


class CombustibleViewSet(viewsets.ModelViewSet):
    queryset = Combustible.objects.all()
    serializer_class = CombustibleSerializer


class MarcaViewSet(viewsets.ModelViewSet):
    queryset = Marca.objects.all()
    serializer_class = MarcaSerializer


class ModeloViewSet(viewsets.ModelViewSet):
    queryset = Modelo.objects.all()
    serializer_class = ModeloSerializer


class TipoVehiculoViewSet(viewsets.ModelViewSet):
    queryset = TipoVehiculo.objects.all()
    serializer_class = TipoVehiculoSerializer


class VehiculoViewSet(viewsets.ModelViewSet):
    queryset = Vehiculo.objects.all()
    serializer_class = VehiculoSerializer


class VehiculoClienteViewSet(viewsets.ModelViewSet):
    queryset = VehiculoCliente.objects.all()
    serializer_class = VehiculoClienteSerializer


class EstadoReparacionViewSet(viewsets.ModelViewSet):
    queryset = EstadoReparacion.objects.all()
    serializer_class = EstadoReparacionSerializer


class ReparacionViewSet(viewsets.ModelViewSet):
    queryset = Reparacion.objects.all()
    serializer_class = ReparacionSerializer


class DetalleReparacionViewSet(viewsets.ModelViewSet):
    queryset = DetalleReparacion.objects.all()
    serializer_class = DetalleReparacionSerializer


class ProveedorViewSet(viewsets.ModelViewSet):
    queryset = Proveedor.objects.all()
    serializer_class = ProveedorSerializer


class RepuestoViewSet(viewsets.ModelViewSet):
    queryset = Repuesto.objects.all()
    serializer_class = RepuestoSerializer


class RepuestoProveedorViewSet(viewsets.ModelViewSet):
    queryset = RepuestoProveedor.objects.all()
    serializer_class = RepuestoProveedorSerializer


class RepuestoReparacionViewSet(viewsets.ModelViewSet):
    queryset = RepuestoReparacion.objects.all()
    serializer_class = RepuestoReparacionSerializer


class FacturacionViewSet(viewsets.ModelViewSet):
    queryset = Facturacion.objects.all()
    serializer_class = FacturacionSerializer
