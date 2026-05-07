from rest_framework import generics, permissions, response, status, views

from .exceptions import EmptyCartError, InsufficientBalanceError, InsufficientStockError
from .models import Order
from .serializers import OrderSerializer
from .services import create_order_from_cart


class OrderListView(generics.ListAPIView):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = Order.objects.prefetch_related("items__product")
        if self.request.user.is_staff:
            return queryset
        return queryset.filter(user=self.request.user)


class OrderCreateView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):
        try:
            order = create_order_from_cart(request.user)
        except EmptyCartError as exc:
            return response.Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        except InsufficientBalanceError as exc:
            return response.Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        except InsufficientStockError as exc:
            return response.Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return response.Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)
