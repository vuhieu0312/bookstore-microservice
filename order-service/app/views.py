from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Order, OrderItem
from .serializers import OrderSerializer, OrderItemSerializer
from django.conf import settings
import requests


class OrderListCreate(APIView):
    def get(self, request):
        orders = Order.objects.all()
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = OrderSerializer(data=request.data)
        if serializer.is_valid():
            order = serializer.save()
            # Notify pay-service
            try:
                requests.post(
                    f"{settings.PAY_SERVICE_URL}/payments/",
                    json={
                        "order_id": order.id,
                        "amount": str(order.total_price),
                        "method": order.payment_method,
                    },
                    timeout=5,
                )
            except requests.exceptions.RequestException:
                pass
            # Notify ship-service
            try:
                requests.post(
                    f"{settings.SHIP_SERVICE_URL}/shipments/",
                    json={
                        "order_id": order.id,
                        "address": order.shipping_address,
                    },
                    timeout=5,
                )
            except requests.exceptions.RequestException:
                pass
            return Response(OrderSerializer(order).data, status=201)
        return Response(serializer.errors, status=400)


class OrderDetail(APIView):
    def get(self, request, pk):
        try:
            order = Order.objects.get(pk=pk)
        except Order.DoesNotExist:
            return Response({"error": "Order not found"}, status=404)
        serializer = OrderSerializer(order)
        return Response(serializer.data)

    def put(self, request, pk):
        try:
            order = Order.objects.get(pk=pk)
        except Order.DoesNotExist:
            return Response({"error": "Order not found"}, status=404)
        serializer = OrderSerializer(order, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    def delete(self, request, pk):
        try:
            order = Order.objects.get(pk=pk)
        except Order.DoesNotExist:
            return Response({"error": "Order not found"}, status=404)
        order.delete()
        return Response(status=204)


class OrderItemListCreate(APIView):
    def get(self, request):
        items = OrderItem.objects.all()
        serializer = OrderItemSerializer(items, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = OrderItemSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
