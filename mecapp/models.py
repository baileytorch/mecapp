from django.db import models
from rut_chile import rut_chile
from .utils import ahora, validar_rut, validar_mayoria_edad, anio_curso, opciones_anio


# Create your models here.


class TipoDireccion(models.Model):
    tipo_direccion = models.CharField(max_length=50, blank=False)
    habilitado = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = (
            "Tipos de dirección: Particular, Laboral, Casa Matriz, Sucursal."
        )

    def eliminar_tipo_direccion(self):
        self.habilitado = False
        self.save()

    def __str__(self):
        return self.tipo_direccion


class Comuna(models.Model):
    codigo_comuna = models.CharField(max_length=5, blank=False)
    nombre_comuna = models.CharField(max_length=50, blank=False)
    habilitado = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = "Listado SUBDERE de Comunas."

    def eliminar_comuna(self):
        self.habilitado = False
        self.save()

    def __str__(self):
        return self.nombre_comuna


class Geolocalizacion(models.Model):
    latitud = models.DecimalField(max_digits=8, decimal_places=6, blank=False)
    longitud = models.DecimalField(
        max_digits=8, decimal_places=6, blank=False)
    referencia = models.CharField(blank=True)
    habilitado = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = "Listado Geolocalización de Direcciones."

    def eliminar_geolocalizacion(self):
        self.habilitado = False
        self.save()

    def __str__(self):
        return f'{self.latitud} {self.longitud}'


class Direccion(models.Model):
    comuna = models.ForeignKey(Comuna, on_delete=models.CASCADE, blank=False)
    tipo_direccion = models.ForeignKey(
        TipoDireccion, on_delete=models.CASCADE, blank=False
    )
    calle = models.CharField(max_length=255, blank=False, default="")
    numero = models.CharField(max_length=10, blank=False, default="")
    departamento = models.CharField(max_length=10, blank=True)
    detalles = models.TextField(blank=True)
    geolocalizacion = models.ForeignKey(
        Geolocalizacion, on_delete=models.CASCADE, null=True
    )
    habilitado = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = (
            "Direcciones usadas en Taller, Mecánicos, Clientes y Proveedores."
        )

    def eliminar_direccion(self):
        self.habilitado = False
        self.save()


class Taller(models.Model):
    direccion = models.ForeignKey(
        Direccion, on_delete=models.CASCADE, blank=True)
    nombre_taller = models.CharField(max_length=50, blank=False)
    habilitado = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = "Talleres gestionados por MecApp."

    def eliminar_taller(self):
        self.habilitado = False
        self.save()

    def __str__(self):
        return self.nombre_taller


class TipoMecanico(models.Model):
    tipo_mecanico = models.CharField(max_length=50, blank=False)
    descripcion_tipo_mecanico = models.CharField(max_length=255, blank=True)
    habilitado = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = (
            "Tipos de mecánico: Mecánica General, Eléctrico, Transmición, Frenos, etc."
        )

    def eliminar_tipo_mecanico(self):
        self.habilitado = False
        self.save()

    def __str__(self):
        return self.tipo_mecanico


class RutFormateado(models.CharField):
    def pre_save(self, model_instance, add):
        rut_formateado = super().pre_save(model_instance, add)
        if rut_formateado:
            rut_chile.format_rut_with_dots(rut_formateado)
        return rut_formateado


class Mecanico(models.Model):
    direccion = models.ForeignKey(
        Direccion, on_delete=models.CASCADE, blank=True)
    tipo_mecanico = models.ForeignKey(
        TipoMecanico, on_delete=models.CASCADE, blank=False
    )
    rut_mecanico = RutFormateado(
        max_length=12, blank=False, validators=[validar_rut])
    nombre_mecanico = models.CharField(max_length=100, blank=False)
    fecha_contrato = models.DateField(blank=True)
    salario_mecanico = models.FloatField(blank=True)
    telefono_mecanico = models.CharField(max_length=12, blank=True)
    fecha_nacimiento_mecanico = models.DateField(
        blank=False, validators=[validar_mayoria_edad]
    )
    habilitado = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = (
            "Información de mecánicos: Rut, Nombre, Teléfono, Fecha Contrato, etc."
        )

    def eliminar_mecanico(self):
        self.habilitado = False
        self.save()

    def formatear_rut(self):
        rut_chile.format_rut_with_dots(self.rut_mecanico)
        return self.rut_mecanico

    def __str__(self):
        return f"{self.nombre_mecanico} - {self.rut_mecanico}"


class MecanicoTaller(models.Model):
    mecanico = models.ForeignKey(
        Mecanico, on_delete=models.CASCADE, blank=False)
    taller = models.ForeignKey(Taller, on_delete=models.CASCADE, blank=False)
    habilitado = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = "Mecánicos asignados a un taller."


class Cliente(models.Model):
    direccion = models.ForeignKey(
        Direccion, on_delete=models.CASCADE, blank=True)
    rut_cliente = models.CharField(
        max_length=12, blank=False, validators=[validar_rut])
    razon_social = models.CharField(max_length=255, blank=False)
    correo_contacto = models.EmailField(unique=True, blank=True)
    telefono_contacto = models.CharField(max_length=12, blank=True)
    habilitado = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = (
            "Información de clientes: Rut, Nombre, Teléfono, Correo, etc."
        )


class Combustible(models.Model):
    tipo_combustible = models.CharField(max_length=50, blank=False)
    descripcion_tipo_combustible = models.CharField(max_length=255, blank=True)
    habilitado = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = (
            "Tipos de combustible: Gasolina, Diésel, Gas Licuado, Gas Natural, etc."
        )


class Marca(models.Model):
    nombre_marca = models.CharField(max_length=25, unique=True, blank=False)
    pais_origen = models.CharField(max_length=50, blank=True)
    habilitado = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = "Listado de marcas de vehículos con su país de origen."


class Modelo(models.Model):
    marca = models.ForeignKey(Marca, on_delete=models.CASCADE, blank=False)
    combustible = models.ForeignKey(
        Combustible, on_delete=models.CASCADE, blank=False)
    nombre_modelo = models.CharField(max_length=25, blank=False)
    descripcion_modelo = models.CharField(max_length=255, blank=True)
    puertas = models.IntegerField(blank=False)
    habilitado = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = "Listado de modelos pertenecientes a las marcas registradas."


class TipoVehiculo(models.Model):
    tipo_vehiculo = models.CharField(max_length=25, blank=False)
    descripcion_tipo_vehiculo = models.CharField(max_length=255, blank=True)
    habilitado = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = "Listado de tipos de vehículos: Sedán, Hatchback, SUV, Crossover, Coupé, etc."


class Vehiculo(models.Model):
    modelo = models.ForeignKey(Modelo, on_delete=models.CASCADE, blank=False)
    tipo_vehiculo = models.ForeignKey(
        TipoVehiculo, on_delete=models.CASCADE, blank=False
    )
    anio_vehiculo = models.IntegerField(
        choices=opciones_anio, default=anio_curso, blank=False
    )
    patente_vehiculo = models.CharField(max_length=7, blank=False)
    color_vehiculo = models.CharField(max_length=50, blank=False)
    habilitado = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = (
            "Información de vehículos: Modelo, Tipo de Vehículo, año, patente y color."
        )


class VehiculoCliente(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, blank=False)
    vehiculo = models.ForeignKey(
        Vehiculo, on_delete=models.CASCADE, blank=False)
    taller = models.ForeignKey(Taller, on_delete=models.CASCADE, blank=False)
    habilitado = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = "Registro de vehículos por cliente."


class EstadoReparacion(models.Model):
    estado_reparacion = models.CharField(max_length=50, blank=False)
    habilitado = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = "Listado estados reparación: Ingresado, En Cotización, En Revisión, En Reparación,"


class Reparacion(models.Model):
    vehiculo_cliente = models.ForeignKey(
        VehiculoCliente, on_delete=models.CASCADE, blank=False
    )
    estado_reparacion = models.ForeignKey(
        EstadoReparacion, on_delete=models.CASCADE, blank=False
    )
    motivo_ingreso = models.CharField(max_length=255, blank=False)
    habilitado = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = "Registro de reparación por vehículo ingresado."


class DetalleReparacion(models.Model):
    reparacion = models.ForeignKey(
        Reparacion, on_delete=models.CASCADE, blank=False)
    detalle_reparacion = models.CharField(max_length=255, blank=False)
    requiere_repuestos = models.BooleanField(default=True, blank=False)
    autorizado = models.BooleanField(default=True, blank=False)
    habilitado = models.BooleanField(default=True, blank=False)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = "Registro de detalles asociados a una reparación."


class Proveedor(models.Model):
    direccion = models.ForeignKey(
        Direccion, on_delete=models.CASCADE, blank=True)
    rut_proveedor = models.CharField(
        max_length=12, blank=False, validators=[validar_rut]
    )
    razon_social = models.CharField(max_length=255, blank=False)
    correo_contacto = models.EmailField(unique=True, blank=True)
    telefono_contacto = models.CharField(max_length=12, blank=True)
    habilitado = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = (
            "Registro de proveedores de repuestos con información de contacto."
        )


class Repuesto(models.Model):
    nombre_repuesto = models.CharField(max_length=255, blank=False)
    detalles_repuesto = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = "Registro de repuestos."


class RepuestoProveedor(models.Model):
    proveedor = models.ForeignKey(
        Proveedor, on_delete=models.CASCADE, blank=False)
    repuesto = models.ForeignKey(
        Repuesto, on_delete=models.CASCADE, blank=False)
    valor_repuesto = models.FloatField(blank=True)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = "Registro de repuestos por proveedor."


class RepuestoReparacion(models.Model):
    detalle_reparacion = models.ForeignKey(
        DetalleReparacion, on_delete=models.CASCADE, blank=False
    )
    repuesto_reparacion = models.ForeignKey(
        RepuestoProveedor, on_delete=models.CASCADE, blank=False
    )
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = "Registro de repuestos asociados a una reparación."


class Facturacion(models.Model):
    reparacion = models.ForeignKey(
        Reparacion, on_delete=models.CASCADE, blank=False)
    descripcion = models.CharField(max_length=255, blank=False)
    monto_neto = models.FloatField(blank=False)
    monto_iva = models.FloatField(blank=False)
    pagado = models.BooleanField(default=False, blank=False)
    created_at = models.DateTimeField(default=ahora)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table_comment = "Registro de facturas generadas."
