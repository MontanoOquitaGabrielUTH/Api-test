from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import PerfilUsuario, Pedido, PedidoItem


# ---------------------
# CREAR TOKEN AUTOMÁTICO
# ---------------------
@receiver(post_save, sender=User)
def create_auth_token(sender, instance=None, created=False, **kwargs):
    if created:
        Token.objects.create(user=instance)


# ---------------------
# LOGIN
# ---------------------
class LoginView(ObtainAuthToken):
    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        token = Token.objects.get(key=response.data["token"])
        return Response({
            "success": True,
            "token": token.key,
            "user_id": token.user_id,
            "username": token.user.username
        })


# ---------------------
# PERFIL
# ---------------------
class PerfilView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        return Response({
            "id": user.id,
            "username": user.username,
            "email": user.email,
        })


# ---------------------
# SALDO
# ---------------------
class SaldoView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        perfil = request.user.perfilusuario
        return Response({
            "saldo": str(perfil.saldo)
        })


# ---------------------
# CREAR PEDIDO
# ---------------------
class CrearPedidoView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        productos = request.data.get("productos", [])

        if not productos:
            return Response({
                "success": False,
                "error": "La lista 'productos' está vacía."
            })

        pedido = Pedido.objects.create(user=request.user)

        for p in productos:
            PedidoItem.objects.create(
                pedido=pedido,
                producto_id=p["id"],
                cantidad=p["cantidad"]
            )

        return Response({
            "success": True,
            "pedido_id": pedido.id,
            "productos": productos
        })
