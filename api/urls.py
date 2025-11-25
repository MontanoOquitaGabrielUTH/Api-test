from django.urls import path
from .views import LoginView, PerfilView, SaldoView, CrearPedidoView

urlpatterns = [
    path('auth/login/', LoginView.as_view()),
    path('auth/perfil/', PerfilView.as_view()),
    path('auth/saldo/', SaldoView.as_view()),
    path('pedidos/crear/', CrearPedidoView.as_view()),
]
