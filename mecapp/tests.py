from django.test import TestCase
from django.urls import reverse
from mecapp.models import TipoDireccion

# Create your tests here.


class TipoDireccionTestCase(TestCase):
    def test_crear_tipodireccion(self):
        """
        Test de creación correcta de objeto TipoDireccion.
        """
        instance = TipoDireccion.objects.create(tipo_direccion="Particular")
        self.assertEqual(instance.tipo_direccion, "Particular")
        self.assertTrue(
            TipoDireccion.objects.filter(tipo_direccion="Particular").exists()
        )

    class MyViewTestCase(TestCase):
        def test_my_view_get(self):
            """
            Test para vista de URL retorna status 200 OK.
            """
            response = self.client.get(reverse("my_view_name"))
            self.assertEqual(response.status_code, 200)
            self.assertTemplateUsed(response, "mecapp/my_template.html")
