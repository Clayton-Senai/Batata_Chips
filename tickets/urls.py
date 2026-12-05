from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("carrinho/", views.cart_view, name="cart"),
    path("carrinho/adicionar/<int:pk>/", views.cart_add, name="cart_add"),
    path("carrinho/atualizar/<int:pk>/", views.cart_update, name="cart_update"),
    path("finalizar/", views.checkout, name="checkout"),
    path("pedido/<str:code>/", views.done, name="done"),
]
