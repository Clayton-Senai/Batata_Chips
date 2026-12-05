from decimal import Decimal

from .models import Attraction

MAX_PER_ITEM = 10


class Cart:
    """Carrinho guardado na sessão: {id_da_atração: quantidade}."""

    def __init__(self, session):
        self.session = session
        self.data = session.get("cart", {})

    def _save(self):
        self.session["cart"] = self.data
        self.session.modified = True

    def add(self, attraction_id, qty):
        key = str(attraction_id)
        self.data[key] = min(self.data.get(key, 0) + qty, MAX_PER_ITEM)
        self._save()

    def set(self, attraction_id, qty):
        key = str(attraction_id)
        if qty <= 0:
            self.data.pop(key, None)
        else:
            self.data[key] = min(qty, MAX_PER_ITEM)
        self._save()

    def clear(self):
        self.data = {}
        self._save()

    def count(self):
        return sum(self.data.values())

    def lines(self):
        items = Attraction.objects.filter(id__in=[int(k) for k in self.data], active=True)
        result = []
        for a in items:
            q = self.data[str(a.id)]
            result.append({"attraction": a, "quantity": q, "subtotal": a.price * q})
        return result

    def total(self, lines=None):
        lines = self.lines() if lines is None else lines
        return sum((l["subtotal"] for l in lines), Decimal("0"))
