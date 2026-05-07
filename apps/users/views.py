from rest_framework import generics, permissions, response, status, views
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .serializers import DepositSerializer, ProfileSerializer, RegisterSerializer
from .services import deposit_to_balance


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


class ProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user


class DepositBalanceView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):
        serializer = DepositSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = deposit_to_balance(request.user, serializer.validated_data["amount"])
        return response.Response(ProfileSerializer(user).data, status=status.HTTP_200_OK)


class LoginView(TokenObtainPairView):
    permission_classes = [permissions.AllowAny]


class RefreshTokenView(TokenRefreshView):
    permission_classes = [permissions.AllowAny]
