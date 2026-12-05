from django.contrib import messages
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .cart import Cart
from .forms import CheckoutForm
from .models import Attraction, Order, OrderItem


def _int(value, default=1):
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def home(request):
    attractions = Attraction.objects.filter(active=True)
    return render(request, "tickets/home.html", {"attractions": attractions})


@require_POST
def cart_add(request, pk):
    attraction = get_object_or_404(Attraction, pk=pk, active=True)
    qty = max(1, _int(request.POST.get("quantity")))
    Cart(request.session).add(attraction.pk, qty)
    messages.success(request, f"{qty}x ingresso para {attraction.name} no carrinho.")
    return redirect(request.POST.get("next") or "home")


@require_POST
def cart_update(request, pk):
    Cart(request.session).set(pk, _int(request.POST.get("quantity"), 0))
    return redirect("cart")


def cart_view(request):
    cart = Cart(request.session)
    lines = cart.lines()
    return render(request, "tickets/cart.html", {"lines": lines, "total": cart.total(lines)})


def checkout(request):
    cart = Cart(request.session)
    lines = cart.lines()
    if not lines:
        messages.info(request, "Seu carrinho está vazio. Escolha uma atração.")
        return redirect("home")
    total = cart.total(lines)
    form = CheckoutForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            order = Order.objects.create(total=total, **form.cleaned_data)
            OrderItem.objects.bulk_create([
                OrderItem(order=order, attraction=l["attraction"], quantity=l["quantity"],
                          unit_price=l["attraction"].price) for l in lines
            ])
        cart.clear()
        return redirect("done", code=order.code)
    return render(request, "tickets/checkout.html", {"form": form, "lines": lines, "total": total})


def done(request, code):
    order = get_object_or_404(Order, code=code)
    return render(request, "tickets/done.html", {"order": order})
