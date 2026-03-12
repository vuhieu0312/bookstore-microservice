from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Customer, Address, Job
from .serializers import CustomerSerializer, AddressSerializer
import requests

CART_SERVICE_URL = "http://cart-service:8000"


# ── JOBS ENUM ───────────────────────────────────────────────────────────────
class JobListView(APIView):
    def get(self, request):
        return Response([{'value': v, 'display': d} for v, d in Job.choices])


# ── CUSTOMERS ─────────────────────────────────────────────────────────────────
class CustomerListCreate(APIView):
    def get(self, request):
        email = request.query_params.get('email')
        customers = Customer.objects.prefetch_related('addresses').all()
        if email:
            customers = customers.filter(email__iexact=email)
        return Response(CustomerSerializer(customers, many=True).data)

    def post(self, request):
        serializer = CustomerSerializer(data=request.data)
        if serializer.is_valid():
            customer = serializer.save()
            try:
                requests.post(
                    f"{CART_SERVICE_URL}/carts/",
                    json={"customer_id": customer.id},
                    timeout=5,
                )
            except requests.exceptions.RequestException:
                pass
            return Response(CustomerSerializer(customer).data, status=201)
        return Response(serializer.errors, status=400)


class CustomerDetail(APIView):
    def _get(self, pk):
        try:
            return Customer.objects.prefetch_related('addresses').get(pk=pk)
        except Customer.DoesNotExist:
            return None

    def get(self, request, pk):
        customer = self._get(pk)
        if not customer:
            return Response({'error': 'Customer not found'}, status=404)
        return Response(CustomerSerializer(customer).data)

    def put(self, request, pk):
        """updateCustomer() — cập nhật thông tin khách hàng (partial)."""
        customer = self._get(pk)
        if not customer:
            return Response({'error': 'Customer not found'}, status=404)
        # Dùng method model
        data = {k: v for k, v in request.data.items() if k != 'email'}  # email không đổi
        updated = customer.updateCustomer(**data)
        return Response(CustomerSerializer(updated).data)

    def patch(self, request, pk):
        customer = self._get(pk)
        if not customer:
            return Response({'error': 'Customer not found'}, status=404)
        s = CustomerSerializer(customer, data=request.data, partial=True)
        if s.is_valid():
            s.save()
            return Response(s.data)
        return Response(s.errors, status=400)

    def delete(self, request, pk):
        customer = self._get(pk)
        if not customer:
            return Response({'error': 'Customer not found'}, status=404)
        customer.delete()
        return Response(status=204)


# ── CUSTOMER CART ACTIONS ────────────────────────────────────────────────────
class CustomerCartView(APIView):
    """
    POST /customers/<pk>/cart/
    Body: {"action": "add"|"remove"|"clear", "book_id": <int>, "quantity": <int>}
    Gọi updateCart() trên model để thao tác giỏ hàng.
    """
    def post(self, request, pk):
        try:
            customer = Customer.objects.get(pk=pk)
        except Customer.DoesNotExist:
            return Response({'error': 'Customer not found'}, status=404)

        action   = request.data.get('action')
        book_id  = request.data.get('book_id')
        quantity = int(request.data.get('quantity', 1))

        if not action:
            return Response({'error': 'Thiếu trường action'}, status=400)
        if action in ('add', 'remove') and not book_id:
            return Response({'error': 'Thiếu trường book_id'}, status=400)

        try:
            status_code = customer.updateCart(
                cart_service_url=CART_SERVICE_URL,
                action=action,
                book_id=book_id,
                quantity=quantity,
            )
            return Response({'action': action, 'status': status_code})
        except ValueError as e:
            return Response({'error': str(e)}, status=400)
        except Exception as e:
            return Response({'error': f'Lỗi cart-service: {e}'}, status=502)


# ── ADDRESSES ─────────────────────────────────────────────────────────────────
class CustomerAddressListCreate(APIView):
    """GET /customers/<pk>/addresses/  — POST để thêm địa chỉ mới."""
    def _customer(self, pk):
        try:
            return Customer.objects.get(pk=pk)
        except Customer.DoesNotExist:
            return None

    def get(self, request, pk):
        customer = self._customer(pk)
        if not customer:
            return Response({'error': 'Customer not found'}, status=404)
        return Response(AddressSerializer(customer.addresses.all(), many=True).data)

    def post(self, request, pk):
        customer = self._customer(pk)
        if not customer:
            return Response({'error': 'Customer not found'}, status=404)
        s = AddressSerializer(data=request.data)
        if s.is_valid():
            s.save(customer=customer)
            return Response(s.data, status=201)
        return Response(s.errors, status=400)


class AddressDetail(APIView):
    """GET/PUT/PATCH/DELETE /addresses/<pk>/"""
    def _get(self, pk):
        try:
            return Address.objects.get(pk=pk)
        except Address.DoesNotExist:
            return None

    def get(self, request, pk):
        addr = self._get(pk)
        if not addr:
            return Response({'error': 'Address not found'}, status=404)
        return Response(AddressSerializer(addr).data)

    def put(self, request, pk):
        addr = self._get(pk)
        if not addr:
            return Response({'error': 'Address not found'}, status=404)
        s = AddressSerializer(addr, data=request.data)
        if s.is_valid():
            s.save()
            return Response(s.data)
        return Response(s.errors, status=400)

    def patch(self, request, pk):
        addr = self._get(pk)
        if not addr:
            return Response({'error': 'Address not found'}, status=404)
        s = AddressSerializer(addr, data=request.data, partial=True)
        if s.is_valid():
            s.save()
            return Response(s.data)
        return Response(s.errors, status=400)

    def delete(self, request, pk):
        addr = self._get(pk)
        if not addr:
            return Response({'error': 'Address not found'}, status=404)
        addr.delete()
        return Response(status=204)
