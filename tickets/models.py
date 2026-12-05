import secrets

from django.db import models
from django.templatetags.static import static


class Attraction(models.Model):
    name = models.CharField("nome", max_length=80)
    slug = models.SlugField(unique=True)
    tagline = models.CharField("resumo", max_length=120)
    description = models.TextField("descrição")
    price = models.DecimalField("preço (R$)", max_digits=8, decimal_places=2)
    min_height_cm = models.PositiveIntegerField("altura mínima (cm)", null=True, blank=True)
    duration_min = models.PositiveIntegerField("duração (min)", default=3)
    image_url = models.URLField(
        "URL da foto", blank=True,
        help_text="Cole aqui a URL de uma foto (ex.: Supabase Storage). Vazio = ilustração padrão.")
    active = models.BooleanField("ativa", default=True)
    position = models.PositiveIntegerField("ordem", default=0)

    class Meta:
        ordering = ["position", "name"]
        verbose_name = "atração"
        verbose_name_plural = "atrações"

    def __str__(self):
        return self.name

    @property
    def photo(self):
        return self.image_url or static(f"tickets/img/{self.slug}.svg")


def _code():
    return secrets.token_hex(4).upper()


class Order(models.Model):
    code = models.CharField("código", max_length=8, unique=True, default=_code)
    name = models.CharField("nome", max_length=120)
    email = models.EmailField()
    visit_date = models.DateField("data da visita")
    total = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "pedido"
        verbose_name_plural = "pedidos"

    def __str__(self):
        return f"Pedido {self.code} - {self.name}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    attraction = models.ForeignKey(Attraction, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=8, decimal_places=2)

    @property
    def subtotal(self):
        return self.quantity * self.unit_price
