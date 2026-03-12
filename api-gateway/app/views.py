from django.shortcuts import render, redirect
from functools import wraps
import requests

BOOK_SERVICE_URL = "http://book-service:8000"
CART_SERVICE_URL = "http://cart-service:8000"
CUSTOMER_SERVICE_URL = "http://customer-service:8000"
STAFF_SERVICE_URL = "http://staff-service:8000"
MANAGER_SERVICE_URL = "http://manager-service:8000"
CATALOG_SERVICE_URL = "http://catalog-service:8000"
ORDER_SERVICE_URL = "http://order-service:8000"
PAY_SERVICE_URL = "http://pay-service:8000"
SHIP_SERVICE_URL = "http://ship-service:8000"
COMMENT_RATE_SERVICE_URL = "http://comment-rate-service:8000"
RECOMMENDER_SERVICE_URL = "http://recommender-ai-service:8000"


# ── HOME ──────────────────────────────────────────────────────────────────────
def home(request):
    try:
        books = requests.get(f"{BOOK_SERVICE_URL}/books/", timeout=5).json()
        books = books[:8]
    except Exception:
        books = []
    try:
        recommended = requests.get(f"{RECOMMENDER_SERVICE_URL}/recommendations/", params={"limit": 4}, timeout=5).json().get("recommendations", [])
    except Exception:
        recommended = []
    return render(request, "home.html", {"books": books, "recommended": recommended})


# ── BOOKS ─────────────────────────────────────────────────────────────────────
def book_list(request):
    error = None
    if request.method == "POST":
        payload = {
            "title": request.POST.get("title"),
            "author": request.POST.get("author"),
            "price": request.POST.get("price"),
            "stock": request.POST.get("stock"),
        }
        try:
            requests.post(f"{BOOK_SERVICE_URL}/books/", json=payload, timeout=5)
        except requests.exceptions.RequestException:
            error = "Cannot connect to book-service."
        return redirect("book_list")

    try:
        r = requests.get(f"{BOOK_SERVICE_URL}/books/", timeout=5)
        books = r.json()
    except requests.exceptions.RequestException:
        books = []
        error = "Cannot connect to book-service."
    return render(request, "books.html", {"books": books, "error": error})


def book_delete(request, pk):
    try:
        requests.delete(f"{BOOK_SERVICE_URL}/books/{pk}/", timeout=5)
    except requests.exceptions.RequestException:
        pass
    return redirect("book_list")


# ── CUSTOMERS ─────────────────────────────────────────────────────────────────
def customer_list(request):
    error = None
    if request.method == "POST":
        payload = {
            "name": request.POST.get("name"),
            "email": request.POST.get("email"),
        }
        try:
            requests.post(f"{CUSTOMER_SERVICE_URL}/customers/", json=payload, timeout=5)
        except requests.exceptions.RequestException:
            error = "Cannot connect to customer-service."
        return redirect("customer_list")

    try:
        r = requests.get(f"{CUSTOMER_SERVICE_URL}/customers/", timeout=5)
        customers = r.json()
    except requests.exceptions.RequestException:
        customers = []
        error = "Cannot connect to customer-service."
    return render(request, "customers.html", {"customers": customers, "error": error})


# ── CART ──────────────────────────────────────────────────────────────────────
def view_cart(request, customer_id):
    error = None
    if request.method == "POST":
        cart_id = request.POST.get("cart_id")
        payload = {
            "cart": cart_id,
            "book_id": request.POST.get("book_id"),
            "quantity": request.POST.get("quantity"),
        }
        try:
            requests.post(f"{CART_SERVICE_URL}/cart-items/", json=payload, timeout=5)
        except requests.exceptions.RequestException:
            error = "Cannot connect to cart-service."
        return redirect("view_cart", customer_id=customer_id)

    items = []
    cart_id = None
    try:
        # get cart info
        r_cart = requests.get(f"{CART_SERVICE_URL}/carts/{customer_id}/", timeout=5)
        items = r_cart.json()
        # get cart id via carts list
        r_all = requests.get(f"{CART_SERVICE_URL}/carts/", timeout=5)
        for c in r_all.json():
            if c.get("customer_id") == customer_id:
                cart_id = c.get("id")
                break
    except requests.exceptions.RequestException:
        error = "Cannot connect to cart-service."

    try:
        r_books = requests.get(f"{BOOK_SERVICE_URL}/books/", timeout=5)
        books = r_books.json()
    except requests.exceptions.RequestException:
        books = []

    return render(request, "cart.html", {
        "items": items,
        "customer_id": customer_id,
        "cart_id": cart_id,
        "books": books,
        "error": error,
    })


# ── STAFF ─────────────────────────────────────────────────────────────────────
def staff_list(request):
    error = None
    if request.method == "POST":
        payload = {
            "name": request.POST.get("name"),
            "email": request.POST.get("email"),
            "role": request.POST.get("role"),
            "phone": request.POST.get("phone", ""),
        }
        try:
            requests.post(f"{STAFF_SERVICE_URL}/staff/", json=payload, timeout=5)
        except requests.exceptions.RequestException:
            error = "Cannot connect to staff-service."
        return redirect("staff_list")

    try:
        r = requests.get(f"{STAFF_SERVICE_URL}/staff/", timeout=5)
        staff = r.json()
    except requests.exceptions.RequestException:
        staff = []
        error = "Cannot connect to staff-service."
    return render(request, "staff.html", {"staff": staff, "error": error})


def staff_delete(request, pk):
    try:
        requests.delete(f"{STAFF_SERVICE_URL}/staff/{pk}/", timeout=5)
    except requests.exceptions.RequestException:
        pass
    return redirect("staff_list")


# ── MANAGERS ──────────────────────────────────────────────────────────────────
def manager_list(request):
    error = None
    if request.method == "POST":
        payload = {
            "name": request.POST.get("name"),
            "email": request.POST.get("email"),
            "department": request.POST.get("department"),
            "phone": request.POST.get("phone", ""),
        }
        try:
            requests.post(f"{MANAGER_SERVICE_URL}/managers/", json=payload, timeout=5)
        except requests.exceptions.RequestException:
            error = "Cannot connect to manager-service."
        return redirect("manager_list")

    try:
        r = requests.get(f"{MANAGER_SERVICE_URL}/managers/", timeout=5)
        managers = r.json()
    except requests.exceptions.RequestException:
        managers = []
        error = "Cannot connect to manager-service."
    return render(request, "managers.html", {"managers": managers, "error": error})


def manager_delete(request, pk):
    try:
        requests.delete(f"{MANAGER_SERVICE_URL}/managers/{pk}/", timeout=5)
    except requests.exceptions.RequestException:
        pass
    return redirect("manager_list")


# ── CATALOG ───────────────────────────────────────────────────────────────────
def catalog_list(request):
    error = None
    if request.method == "POST":
        payload = {
            "name": request.POST.get("name"),
            "description": request.POST.get("description", ""),
        }
        try:
            requests.post(f"{CATALOG_SERVICE_URL}/categories/", json=payload, timeout=5)
        except requests.exceptions.RequestException:
            error = "Cannot connect to catalog-service."
        return redirect("catalog_list")

    try:
        r = requests.get(f"{CATALOG_SERVICE_URL}/categories/", timeout=5)
        categories = r.json()
    except requests.exceptions.RequestException:
        categories = []
        error = "Cannot connect to catalog-service."
    return render(request, "catalog.html", {"categories": categories, "error": error})


def catalog_delete(request, pk):
    try:
        requests.delete(f"{CATALOG_SERVICE_URL}/categories/{pk}/", timeout=5)
    except requests.exceptions.RequestException:
        pass
    return redirect("catalog_list")


# ── ORDERS ────────────────────────────────────────────────────────────────────
def order_list(request):
    error = None
    if request.method == "POST":
        payload = {
            "customer_id": request.POST.get("customer_id"),
            "total_price": request.POST.get("total_price", "0"),
            "shipping_address": request.POST.get("shipping_address", ""),
            "payment_method": request.POST.get("payment_method", "cash"),
        }
        try:
            requests.post(f"{ORDER_SERVICE_URL}/orders/", json=payload, timeout=5)
        except requests.exceptions.RequestException:
            error = "Cannot connect to order-service."
        return redirect("order_list")

    try:
        r = requests.get(f"{ORDER_SERVICE_URL}/orders/", timeout=5)
        orders = r.json()
    except requests.exceptions.RequestException:
        orders = []
        error = "Cannot connect to order-service."

    try:
        r_c = requests.get(f"{CUSTOMER_SERVICE_URL}/customers/", timeout=5)
        customers = r_c.json()
    except requests.exceptions.RequestException:
        customers = []

    return render(request, "orders.html", {"orders": orders, "customers": customers, "error": error})


def order_delete(request, pk):
    try:
        requests.delete(f"{ORDER_SERVICE_URL}/orders/{pk}/", timeout=5)
    except requests.exceptions.RequestException:
        pass
    return redirect("order_list")


# ── PAYMENTS ──────────────────────────────────────────────────────────────────
def payment_list(request):
    error = None
    try:
        r = requests.get(f"{PAY_SERVICE_URL}/payments/", timeout=5)
        payments = r.json()
    except requests.exceptions.RequestException:
        payments = []
        error = "Cannot connect to pay-service."
    return render(request, "payments.html", {"payments": payments, "error": error})


# ── SHIPMENTS ─────────────────────────────────────────────────────────────────
def shipment_list(request):
    error = None
    try:
        r = requests.get(f"{SHIP_SERVICE_URL}/shipments/", timeout=5)
        shipments = r.json()
    except requests.exceptions.RequestException:
        shipments = []
        error = "Cannot connect to ship-service."
    return render(request, "shipments.html", {"shipments": shipments, "error": error})


# ── REVIEWS ───────────────────────────────────────────────────────────────────
def review_list(request):
    error = None
    if request.method == "POST":
        payload = {
            "customer_id": request.POST.get("customer_id"),
            "book_id": request.POST.get("book_id"),
            "rating": request.POST.get("rating"),
            "comment": request.POST.get("comment", ""),
        }
        try:
            requests.post(f"{COMMENT_RATE_SERVICE_URL}/reviews/", json=payload, timeout=5)
        except requests.exceptions.RequestException:
            error = "Cannot connect to comment-rate-service."
        return redirect("review_list")

    try:
        r = requests.get(f"{COMMENT_RATE_SERVICE_URL}/reviews/", timeout=5)
        reviews = r.json()
    except requests.exceptions.RequestException:
        reviews = []
        error = "Cannot connect to comment-rate-service."

    try:
        r_b = requests.get(f"{BOOK_SERVICE_URL}/books/", timeout=5)
        books = r_b.json()
    except requests.exceptions.RequestException:
        books = []

    try:
        r_c = requests.get(f"{CUSTOMER_SERVICE_URL}/customers/", timeout=5)
        customers = r_c.json()
    except requests.exceptions.RequestException:
        customers = []

    return render(request, "reviews.html", {
        "reviews": reviews,
        "books": books,
        "customers": customers,
        "error": error,
    })


def review_delete(request, pk):
    try:
        requests.delete(f"{COMMENT_RATE_SERVICE_URL}/reviews/{pk}/", timeout=5)
    except requests.exceptions.RequestException:
        pass
    return redirect("review_list")


# ── RECOMMENDATIONS ───────────────────────────────────────────────────────────
def recommendations(request):
    error = None
    limit = request.GET.get("limit", 5)
    try:
        r = requests.get(
            f"{RECOMMENDER_SERVICE_URL}/recommendations/",
            params={"limit": limit},
            timeout=5,
        )
        data = r.json()
        recommended_books = data.get("recommendations", [])
    except requests.exceptions.RequestException:
        recommended_books = []
        error = "Cannot connect to recommender-ai-service."
    return render(request, "recommendations.html", {
        "books": recommended_books,
        "error": error,
    })


# ══════════════════════════════════════════════════════════════════════════════
# USER-FACING VIEWS
# ══════════════════════════════════════════════════════════════════════════════


def login_required_user(func):
    @wraps(func)
    def wrapper(request, *args, **kwargs):
        if not request.session.get('customer_id'):
            return redirect(f"/login/?next={request.path}")
        return func(request, *args, **kwargs)
    return wrapper


def login_required_staff(func):
    @wraps(func)
    def wrapper(request, *args, **kwargs):
        if not request.session.get('staff_id'):
            return redirect('/login/')
        return func(request, *args, **kwargs)
    return wrapper


def login_required_manager(func):
    @wraps(func)
    def wrapper(request, *args, **kwargs):
        if not request.session.get('manager_id'):
            return redirect('/login/')
        return func(request, *args, **kwargs)
    return wrapper


# ── USER: SHOP ────────────────────────────────────────────────────────────────
def shop(request):
    query = request.GET.get('q', '')
    try:
        books = requests.get(f"{BOOK_SERVICE_URL}/books/", timeout=5).json()
    except Exception:
        books = []
    try:
        categories = requests.get(f"{CATALOG_SERVICE_URL}/categories/", timeout=5).json()
    except Exception:
        categories = []
    if query:
        q = query.lower()
        books = [b for b in books if q in b.get('title', '').lower() or q in b.get('author', '').lower()]
    return render(request, "shop.html", {"books": books, "categories": categories, "query": query})


# ── USER: BOOK DETAIL ─────────────────────────────────────────────────────────
def book_detail_view(request, pk):
    if request.method == "POST" and request.session.get('customer_id'):
        try:
            requests.post(f"{COMMENT_RATE_SERVICE_URL}/reviews/", json={
                "customer_id": request.session['customer_id'],
                "book_id": pk,
                "rating": request.POST.get('rating'),
                "comment": request.POST.get('comment', ''),
            }, timeout=5)
        except Exception:
            pass
        return redirect('book_detail', pk=pk)
    try:
        book = requests.get(f"{BOOK_SERVICE_URL}/books/{pk}/", timeout=5).json()
    except Exception:
        return redirect('shop')
    reviews = []
    avg_rating = None
    review_count = 0
    try:
        rev_data = requests.get(f"{COMMENT_RATE_SERVICE_URL}/reviews/book/{pk}/", timeout=5).json()
        reviews = rev_data.get('reviews', [])
        avg_rating = rev_data.get('average_rating')
        review_count = rev_data.get('review_count', 0)
    except Exception:
        pass
    customer_id = request.session.get('customer_id')
    user_already_reviewed = bool(customer_id and any(r['customer_id'] == customer_id for r in reviews))
    return render(request, "book_detail.html", {
        "book": book,
        "reviews": reviews,
        "avg_rating": avg_rating,
        "review_count": review_count,
        "user_already_reviewed": user_already_reviewed,
    })


# ── USER: REGISTER ────────────────────────────────────────────────────────────
def register(request):
    if request.session.get('customer_id'):
        return redirect('home')
    error = None
    if request.method == "POST":
        try:
            r = requests.post(f"{CUSTOMER_SERVICE_URL}/customers/", json={
                "name": request.POST.get("name"),
                "email": request.POST.get("email"),
            }, timeout=5)
            if r.status_code == 201:
                c = r.json()
                request.session['customer_id'] = c['id']
                request.session['customer_name'] = c['name']
                return redirect('home')
            error = r.json()
        except Exception:
            error = "Không thể kết nối đến dịch vụ."
    return render(request, "register.html", {"error": error})


# ── USER: LOGIN (ROLE-BASED) ──────────────────────────────────────────────────
def login_view(request):
    # Redirect if already logged in
    if request.session.get('customer_id'):
        return redirect('home')
    if request.session.get('staff_id'):
        return redirect('staff_dashboard')
    if request.session.get('manager_id'):
        return redirect('manager_dashboard')

    error = None
    next_url = request.GET.get('next', '')
    if request.method == "POST":
        role = request.POST.get('role', 'customer')
        email = request.POST.get('email', '').strip()
        next_url = request.POST.get('next', '')

        if role == 'customer':
            try:
                r = requests.get(f"{CUSTOMER_SERVICE_URL}/customers/", params={"email": email}, timeout=5)
                customers = r.json()
                if customers:
                    c = customers[0]
                    request.session['customer_id'] = c['id']
                    request.session['customer_name'] = c['name']
                    request.session['role'] = 'customer'
                    return redirect(next_url or '/shop/')
                error = "Email không tồn tại. Vui lòng đăng ký trước."
            except Exception:
                error = "Không thể kết nối đến dịch vụ."

        elif role == 'staff':
            try:
                r = requests.get(f"{STAFF_SERVICE_URL}/staff/", params={"email": email}, timeout=5)
                staff_list = r.json()
                if staff_list:
                    s = staff_list[0]
                    request.session['staff_id'] = s['id']
                    request.session['staff_name'] = s['name']
                    request.session['staff_role'] = s.get('role', 'staff')
                    request.session['role'] = 'staff'
                    return redirect('staff_dashboard')
                error = "Email nhân viên không tồn tại trong hệ thống."
            except Exception:
                error = "Không thể kết nối đến dịch vụ."

        elif role == 'manager':
            try:
                r = requests.get(f"{MANAGER_SERVICE_URL}/managers/", params={"email": email}, timeout=5)
                mgr_list = r.json()
                if mgr_list:
                    m = mgr_list[0]
                    request.session['manager_id'] = m['id']
                    request.session['manager_name'] = m['name']
                    request.session['manager_dept'] = m.get('department', '')
                    request.session['role'] = 'manager'
                    return redirect('manager_dashboard')
                error = "Email quản lý không tồn tại trong hệ thống."
            except Exception:
                error = "Không thể kết nối đến dịch vụ."

    return render(request, "login.html", {"error": error, "next": next_url})


# ── USER: LOGOUT ──────────────────────────────────────────────────────────────
def logout_view(request):
    request.session.flush()
    return redirect('home')


# ── USER: MY CART ─────────────────────────────────────────────────────────────
@login_required_user
def my_cart(request):
    customer_id = request.session['customer_id']
    items = []
    total = 0.0
    error = None
    try:
        r_items = requests.get(f"{CART_SERVICE_URL}/carts/{customer_id}/", timeout=5)
        raw_items = r_items.json() if r_items.status_code == 200 else []
        books_dict = {b['id']: b for b in requests.get(f"{BOOK_SERVICE_URL}/books/", timeout=5).json()}
        for item in raw_items:
            book = books_dict.get(item.get('book_id'))
            if book:
                item['book'] = book
                item['subtotal'] = round(float(book['price']) * int(item.get('quantity', 1)), 2)
                total += item['subtotal']
                items.append(item)
    except Exception:
        error = "Không thể tải giỏ hàng."
    return render(request, "my_cart.html", {"items": items, "total": round(total, 2), "error": error})


# ── USER: ADD TO CART ─────────────────────────────────────────────────────────
@login_required_user
def add_to_cart(request, book_id):
    if request.method != 'POST':
        return redirect('shop')
    customer_id = request.session['customer_id']
    try:
        all_carts = requests.get(f"{CART_SERVICE_URL}/carts/", timeout=5).json()
        cart = next((c for c in all_carts if c.get('customer_id') == customer_id), None)
        if not cart:
            cart = requests.post(f"{CART_SERVICE_URL}/carts/", json={"customer_id": customer_id}, timeout=5).json()
        requests.post(f"{CART_SERVICE_URL}/cart-items/", json={
            "cart": cart['id'],
            "book_id": book_id,
            "quantity": int(request.POST.get('quantity', 1)),
        }, timeout=5)
    except Exception:
        pass
    next_url = request.POST.get('next', f'/book/{book_id}/')
    return redirect(next_url)


# ── USER: REMOVE FROM CART ────────────────────────────────────────────────────
@login_required_user
def remove_from_cart(request, item_id):
    if request.method == 'POST':
        try:
            requests.delete(f"{CART_SERVICE_URL}/cart-items/{item_id}/", timeout=5)
        except Exception:
            pass
    return redirect('my_cart')


# ── USER: CHECKOUT ────────────────────────────────────────────────────────────
@login_required_user
def checkout(request):
    customer_id = request.session['customer_id']
    items = []
    total = 0.0
    try:
        raw_items = requests.get(f"{CART_SERVICE_URL}/carts/{customer_id}/", timeout=5).json()
        books_dict = {b['id']: b for b in requests.get(f"{BOOK_SERVICE_URL}/books/", timeout=5).json()}
        for item in raw_items:
            book = books_dict.get(item.get('book_id'))
            if book:
                item['book'] = book
                item['subtotal'] = round(float(book['price']) * int(item.get('quantity', 1)), 2)
                total += item['subtotal']
                items.append(item)
    except Exception:
        pass
    if not items:
        return redirect('my_cart')
    error = None
    if request.method == 'POST':
        try:
            r_order = requests.post(f"{ORDER_SERVICE_URL}/orders/", json={
                "customer_id": customer_id,
                "total_price": str(round(total, 2)),
                "shipping_address": request.POST.get('shipping_address', ''),
                "payment_method": request.POST.get('payment_method', 'cash'),
            }, timeout=5)
            if r_order.status_code == 201:
                order_id = r_order.json()['id']
                for item in items:
                    try:
                        requests.post(f"{ORDER_SERVICE_URL}/order-items/", json={
                            "order": order_id,
                            "book_id": item['book_id'],
                            "quantity": item['quantity'],
                            "unit_price": str(item['book']['price']),
                        }, timeout=5)
                    except Exception:
                        pass
                try:
                    requests.delete(f"{CART_SERVICE_URL}/carts/{customer_id}/clear/", timeout=5)
                except Exception:
                    pass
                return redirect('order_success', pk=order_id)
            error = "Không thể tạo đơn hàng. Vui lòng thử lại."
        except Exception:
            error = "Không thể kết nối đến dịch vụ đặt hàng."
    return render(request, "checkout.html", {"items": items, "total": round(total, 2), "error": error})


# ── USER: ORDER SUCCESS ───────────────────────────────────────────────────────
@login_required_user
def order_success(request, pk):
    try:
        order = requests.get(f"{ORDER_SERVICE_URL}/orders/{pk}/", timeout=5).json()
    except Exception:
        order = {"id": pk}
    return render(request, "order_success.html", {"order": order})


# ── USER: MY ORDERS ───────────────────────────────────────────────────────────
@login_required_user
def my_orders(request):
    customer_id = request.session['customer_id']
    orders = []
    try:
        all_orders = requests.get(f"{ORDER_SERVICE_URL}/orders/", timeout=5).json()
        orders = sorted(
            [o for o in all_orders if o.get('customer_id') == customer_id],
            key=lambda o: o.get('created_at', ''),
            reverse=True,
        )
        try:
            ships = {s['order_id']: s for s in requests.get(f"{SHIP_SERVICE_URL}/shipments/", timeout=5).json()}
        except Exception:
            ships = {}
        try:
            pays = {p['order_id']: p for p in requests.get(f"{PAY_SERVICE_URL}/payments/", timeout=5).json()}
        except Exception:
            pays = {}
        for o in orders:
            o['shipment'] = ships.get(o['id'])
            o['payment'] = pays.get(o['id'])
    except Exception:
        pass
    return render(request, "my_orders.html", {"orders": orders})


# ══════════════════════════════════════════════════════════════════════════════
# STAFF PORTAL VIEWS
# ══════════════════════════════════════════════════════════════════════════════

@login_required_staff
def staff_dashboard(request):
    try:
        books = requests.get(f"{BOOK_SERVICE_URL}/books/", timeout=5).json()
        low_stock = [b for b in books if int(b.get('stock', 0)) <= 5]
    except Exception:
        books = []; low_stock = []
    try:
        orders = requests.get(f"{ORDER_SERVICE_URL}/orders/", timeout=5).json()
        pending_orders = [o for o in orders if o.get('status') in ('pending', 'processing')]
    except Exception:
        orders = []; pending_orders = []
    try:
        shipments = requests.get(f"{SHIP_SERVICE_URL}/shipments/", timeout=5).json()
        pending_shipments = [s for s in shipments if s.get('status') not in ('delivered', 'cancelled')]
    except Exception:
        shipments = []; pending_shipments = []
    return render(request, "staff_dashboard.html", {
        "total_books": len(books),
        "low_stock_count": len(low_stock),
        "low_stock": low_stock[:6],
        "pending_orders_count": len(pending_orders),
        "pending_shipments_count": len(pending_shipments),
        "recent_orders": orders[:8],
    })


@login_required_staff
def staff_portal_books(request):
    error = None
    success = None
    if request.method == "POST":
        book_id = request.POST.get("book_id")
        new_stock = request.POST.get("stock")
        try:
            book_data = requests.get(f"{BOOK_SERVICE_URL}/books/{book_id}/", timeout=5).json()
            book_data["stock"] = int(new_stock)
            requests.put(f"{BOOK_SERVICE_URL}/books/{book_id}/", json=book_data, timeout=5)
            success = "Đã cập nhật số lượng tồn kho."
        except Exception:
            error = "Không thể cập nhật tồn kho."
    try:
        books = requests.get(f"{BOOK_SERVICE_URL}/books/", timeout=5).json()
    except Exception:
        books = []
    return render(request, "staff_books.html", {"books": books, "error": error, "success": success})


@login_required_staff
def staff_portal_orders(request):
    error = None
    success = None
    if request.method == "POST":
        order_id = request.POST.get("order_id")
        status = request.POST.get("status")
        try:
            r = requests.get(f"{ORDER_SERVICE_URL}/orders/{order_id}/", timeout=5).json()
            r["status"] = status
            requests.put(f"{ORDER_SERVICE_URL}/orders/{order_id}/", json=r, timeout=5)
            success = "Đã cập nhật trạng thái đơn hàng."
        except Exception:
            error = "Không thể cập nhật trạng thái."
    try:
        orders = requests.get(f"{ORDER_SERVICE_URL}/orders/", timeout=5).json()
        orders = sorted(orders, key=lambda o: o.get('created_at', ''), reverse=True)
    except Exception:
        orders = []
    return render(request, "staff_orders.html", {"orders": orders, "error": error, "success": success})


@login_required_staff
def staff_portal_shipments(request):
    error = None
    success = None
    if request.method == "POST":
        ship_id = request.POST.get("shipment_id")
        status = request.POST.get("status")
        tracking = request.POST.get("tracking_number", "").strip()
        try:
            r = requests.get(f"{SHIP_SERVICE_URL}/shipments/{ship_id}/", timeout=5).json()
            r["status"] = status
            if tracking:
                r["tracking_number"] = tracking
            requests.put(f"{SHIP_SERVICE_URL}/shipments/{ship_id}/", json=r, timeout=5)
            success = "Đã cập nhật thông tin vận chuyển."
        except Exception:
            error = "Không thể cập nhật vận chuyển."
    try:
        shipments = requests.get(f"{SHIP_SERVICE_URL}/shipments/", timeout=5).json()
    except Exception:
        shipments = []
    return render(request, "staff_shipments.html", {"shipments": shipments, "error": error, "success": success})


# ══════════════════════════════════════════════════════════════════════════════
# MANAGER PORTAL VIEWS
# ══════════════════════════════════════════════════════════════════════════════

@login_required_manager
def manager_dashboard(request):
    try:
        books = requests.get(f"{BOOK_SERVICE_URL}/books/", timeout=5).json()
    except Exception:
        books = []
    try:
        customers = requests.get(f"{CUSTOMER_SERVICE_URL}/customers/", timeout=5).json()
    except Exception:
        customers = []
    try:
        orders = requests.get(f"{ORDER_SERVICE_URL}/orders/", timeout=5).json()
        total_revenue = sum(float(o.get('total_price', 0)) for o in orders)
        status_counts = {}
        for o in orders:
            s = o.get('status', 'pending')
            status_counts[s] = status_counts.get(s, 0) + 1
    except Exception:
        orders = []; total_revenue = 0.0; status_counts = {}
    try:
        staff_members = requests.get(f"{STAFF_SERVICE_URL}/staff/", timeout=5).json()
    except Exception:
        staff_members = []
    return render(request, "manager_dashboard.html", {
        "total_books": len(books),
        "total_customers": len(customers),
        "total_orders": len(orders),
        "total_revenue": round(total_revenue, 2),
        "total_staff": len(staff_members),
        "status_counts": status_counts,
        "recent_orders": orders[-6:],
    })


@login_required_manager
def manager_portal_books(request):
    error = None
    if request.method == "POST":
        action = request.POST.get("action")
        try:
            if action == "add":
                requests.post(f"{BOOK_SERVICE_URL}/books/", json={
                    "title": request.POST.get("title"),
                    "author": request.POST.get("author"),
                    "price": request.POST.get("price"),
                    "stock": request.POST.get("stock", 0),
                }, timeout=5)
            elif action == "delete":
                requests.delete(f"{BOOK_SERVICE_URL}/books/{request.POST.get('book_id')}/", timeout=5)
        except Exception:
            error = "Thao tác thất bại."
        return redirect("manager_portal_books")
    try:
        books = requests.get(f"{BOOK_SERVICE_URL}/books/", timeout=5).json()
    except Exception:
        books = []
    return render(request, "manager_books.html", {"books": books, "error": error})


@login_required_manager
def manager_portal_staff(request):
    error = None
    if request.method == "POST":
        action = request.POST.get("action")
        try:
            if action == "add":
                requests.post(f"{STAFF_SERVICE_URL}/staff/", json={
                    "name": request.POST.get("name"),
                    "email": request.POST.get("email"),
                    "role": request.POST.get("role", "staff"),
                    "phone": request.POST.get("phone", ""),
                }, timeout=5)
            elif action == "delete":
                requests.delete(f"{STAFF_SERVICE_URL}/staff/{request.POST.get('staff_id')}/", timeout=5)
        except Exception:
            error = "Thao tác thất bại."
        return redirect("manager_portal_staff")
    try:
        staff_members = requests.get(f"{STAFF_SERVICE_URL}/staff/", timeout=5).json()
    except Exception:
        staff_members = []
    return render(request, "manager_staff.html", {"staff_members": staff_members, "error": error})


@login_required_manager
def manager_portal_orders(request):
    try:
        orders = requests.get(f"{ORDER_SERVICE_URL}/orders/", timeout=5).json()
        orders = sorted(orders, key=lambda o: o.get('created_at', ''), reverse=True)
    except Exception:
        orders = []
    try:
        payments = requests.get(f"{PAY_SERVICE_URL}/payments/", timeout=5).json()
        pays_dict = {p['order_id']: p for p in payments}
    except Exception:
        pays_dict = {}
    try:
        ships_dict = {s['order_id']: s for s in requests.get(f"{SHIP_SERVICE_URL}/shipments/", timeout=5).json()}
    except Exception:
        ships_dict = {}
    for o in orders:
        o['payment'] = pays_dict.get(o['id'])
        o['shipment'] = ships_dict.get(o['id'])
    return render(request, "manager_orders.html", {"orders": orders})


@login_required_manager
def manager_portal_catalog(request):
    error = None
    if request.method == "POST":
        action = request.POST.get("action")
        try:
            if action == "add":
                requests.post(f"{CATALOG_SERVICE_URL}/categories/", json={
                    "name": request.POST.get("name"),
                    "description": request.POST.get("description", ""),
                }, timeout=5)
            elif action == "delete":
                requests.delete(f"{CATALOG_SERVICE_URL}/categories/{request.POST.get('category_id')}/", timeout=5)
        except Exception:
            error = "Thao tác thất bại."
        return redirect("manager_portal_catalog")
    try:
        categories = requests.get(f"{CATALOG_SERVICE_URL}/categories/", timeout=5).json()
    except Exception:
        categories = []
    return render(request, "manager_catalog.html", {"categories": categories, "error": error})

