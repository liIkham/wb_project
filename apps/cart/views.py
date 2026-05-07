from rest_framework import generics, permissions, response, status, views

from .serializers import CartItemUpdateSerializer, CartItemWriteSerializer, CartSerializer
from .services import add_product_to_cart, change_cart_item_quantity, get_or_create_cart, remove_cart_item


class CartView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, *args, **kwargs):
        cart = get_or_create_cart(request.user)
        return response.Response(CartSerializer(cart).data)


class CartItemCreateView(generics.CreateAPIView):
    serializer_class = CartItemWriteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        add_product_to_cart(
            request.user,
            serializer.validated_data["product_id"],
            serializer.validated_data["quantity"],
        )
        cart = get_or_create_cart(request.user)
        return response.Response(CartSerializer(cart).data, status=status.HTTP_201_CREATED)


class CartItemDetailView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def patch(self, request, item_id, *args, **kwargs):
        serializer = CartItemUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        change_cart_item_quantity(request.user, item_id, serializer.validated_data["quantity"])
        cart = get_or_create_cart(request.user)
        return response.Response(CartSerializer(cart).data)

    def delete(self, request, item_id, *args, **kwargs):
        remove_cart_item(request.user, item_id)
        return response.Response(status=status.HTTP_204_NO_CONTENT)
