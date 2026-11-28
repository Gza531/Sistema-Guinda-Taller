from rest_framework import serializers

from ventas.models import Venta

from .models import Envio

class EnvioSerializer(serializers.ModelSerializer):
    venta_comprobante = serializers.CharField(
        source="venta.numero_comprobante",
        read_only=True
    )

    cliente_nombre = serializers.CharField(
        source="venta.cliente.__str__",
        read_only=True
    )

    class Meta:
        model = Envio

        fields = [
            "id_envio",
            "venta",
            "venta_comprobante",
            "cliente_nombre",
            "direccion_entrega",
            "costo",
            "costo_cobrado",
            "empresa_transporte",
            "codigo_seguimiento",
            "estado",
            "fecha_despacho",
        ]

        read_only_fields = fields


class SinCostoMixin:
    """
    El costo del envío no se carga desde Envíos: se calcula por zona y se cobra
    en la venta (tienda web o pedido entregado con envío), y el envío lo copia.
    Si alguien lo manda igual, se avisa en vez de ignorarlo en silencio.
    """

    def validate(self, datos):
        if "costo" in self.initial_data:
            raise serializers.ValidationError({
                "costo": (
                    "El costo del envío no se carga desde Envíos: "
                    "se cobra en la venta y el envío lo toma de ahí."
                )
            })
        return datos


class NuevoEnvioSerializer(SinCostoMixin, serializers.Serializer):
    venta = serializers.PrimaryKeyRelatedField(
        queryset=Venta.objects.all()
    )

    direccion_entrega = serializers.CharField(
        max_length=200,
        required=False,
        allow_blank=True
    )

    empresa_transporte = serializers.CharField(
        max_length=80,
        required=False,
        allow_blank=True
    )

    codigo_seguimiento = serializers.CharField(
        max_length=50,
        required=False,
        allow_blank=True
    )


class EditarEnvioSerializer(SinCostoMixin, serializers.Serializer):
    direccion_entrega = serializers.CharField(
        max_length=200,
        required=False,
        allow_blank=True
    )

    empresa_transporte = serializers.CharField(
        max_length=80,
        required=False,
        allow_blank=True
    )

    codigo_seguimiento = serializers.CharField(
        max_length=50,
        required=False,
        allow_blank=True
    )


class CambiarEstadoEnvioSerializer(serializers.Serializer):
    estado = serializers.ChoiceField(
        choices=Envio.EstadoEnvio.choices
    )

    empresa_transporte = serializers.CharField(
        max_length=80,
        required=False,
        allow_blank=True
    )

    codigo_seguimiento = serializers.CharField(
        max_length=50,
        required=False,
        allow_blank=True
    )
