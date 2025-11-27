from rest_framework import serializers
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
    MiModelo,
    MiModeloRelacionado,
)


class TipoDireccionSerializer(serializers.ModelSerializer):
    class Meta:
        model = TipoDireccion
        fields = "__all__"


class ComunaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comuna
        fields = "__all__"


class DireccionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Direccion
        fields = "__all__"


class TallerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Taller
        fields = "__all__"


class TipoMecanicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = TipoMecanico
        fields = "__all__"


class MecanicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mecanico
        fields = "__all__"


class MecanicoTallerSerializer(serializers.ModelSerializer):
    class Meta:
        model = MecanicoTaller
        fields = "__all__"


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = "__all__"


class CombustibleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Combustible
        fields = "__all__"


class MarcaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Marca
        fields = "__all__"


class ModeloSerializer(serializers.ModelSerializer):
    class Meta:
        model = Modelo
        fields = "__all__"


class TipoVehiculoSerializer(serializers.ModelSerializer):
    class Meta:
        model = TipoVehiculo
        fields = "__all__"


class VehiculoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehiculo
        fields = "__all__"


class VehiculoClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = VehiculoCliente
        fields = "__all__"


class EstadoReparacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstadoReparacion
        fields = "__all__"


class ReparacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reparacion
        fields = "__all__"


class DetalleReparacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = DetalleReparacion
        fields = "__all__"


class ProveedorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Proveedor
        fields = "__all__"


class RepuestoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Repuesto
        fields = "__all__"


class RepuestoProveedorSerializer(serializers.ModelSerializer):
    class Meta:
        model = RepuestoProveedor
        fields = "__all__"


class RepuestoReparacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = RepuestoReparacion
        fields = "__all__"


class FacturacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Facturacion
        fields = "__all__"


class MiModeloSerializer(serializers.ModelSerializer):
    class Meta:
        model = MiModelo
        fields = "__all__"


class MiModeloRelacionadoSerializer(serializers.ModelSerializer):
    class Meta:
        model = MiModeloRelacionado
        fields = "__all__"
