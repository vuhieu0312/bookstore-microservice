# -*- coding: utf-8 -*-
"""Regenerate all user-facing templates for api-gateway."""
import os

TDIR = r"c:\bookstore-microservice\api-gateway\templates"

def w(name, content):
    path = os.path.join(TDIR, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.lstrip("\n"))
    print(f"  OK: {name}")

# ──────────────────────────────────────────────────────────────
# HOME
# ──────────────────────────────────────────────────────────────
w("home.html", """
{% extends "base.html" %}
{% block title %}BookStore — Nhà sách trực tuyến{% endblock %}
{% block content %}
<div class="hero">
  <h1>📚 Chào mừng đến với BookStore</h1>
  <p>Khám phá hàng nghìn cuốn sách hay với giá tốt nhất.<br>Giao hàng nhanh — Thanh toán linh hoạt — Đánh giá tin cậy.</p>
  <div class="hero-btns">
    <a href="/shop/" class="btn btn-white btn-lg">🛍️ Mua sắm ngay</a>
    <a href="/recommendations/" class="btn btn-lg" style="border:2px solid rgba(255,255,255,.5);color:#fff;background:transparent;">✨ Xem gợi ý</a>
  </div>
</div>

<div class="stats">
  <div class="stat-card" style="border-left:4px solid var(--primary);">
    <div style="font-size:1.75rem;margin-bottom:.4rem;">📖</div>
    <div class="stat-label">Đa dạng thể loại</div>
    <div style="font-size:.83rem;color:var(--muted);margin-top:.25rem;">Văn học, kỹ năng, khoa học...</div>
  </div>
  <div class="stat-card" style="border-left:4px solid var(--success);">
    <div style="font-size:1.75rem;margin-bottom:.4rem;">🚚</div>
    <div class="stat-label">Giao hàng nhanh</div>
    <div style="font-size:.83rem;color:var(--muted);margin-top:.25rem;">Nhận hàng trong 2–3 ngày</div>
  </div>
  <div class="stat-card" style="border-left:4px solid var(--accent);">
    <div style="font-size:1.75rem;margin-bottom:.4rem;">💳</div>
    <div class="stat-label">Thanh toán linh hoạt</div>
    <div style="font-size:.83rem;color:var(--muted);margin-top:.25rem;">COD, chuyển khoản, thẻ</div>
  </div>
  <div class="stat-card" style="border-left:4px solid var(--warning);">
    <div style="font-size:1.75rem;margin-bottom:.4rem;">⭐</div>
    <div class="stat-label">Đánh giá tin cậy</div>
    <div style="font-size:.83rem;color:var(--muted);margin-top:.25rem;">Hệ thống review cộng đồng</div>
  </div>
</div>

{% if books %}
<div class="ph">
  <div><h1>🔥 Sách mới nhất</h1><p>Các đầu sách vừa được cập nhật</p></div>
  <a href="/shop/" class="btn btn-outline">Xem tất cả →</a>
</div>
<div class="books-grid">
  {% for book in books %}
  <a class="book-card" href="/book/{{ book.id }}/" style="text-decoration:none;">
    <div class="book-cover">📖</div>
    <div class="book-info">
      <div class="book-title">{{ book.title }}</div>
      <div class="book-author">{{ book.author }}</div>
      <div class="book-price">{{ book.price }}đ</div>
    </div>
  </a>
  {% endfor %}
</div>
{% endif %}

{% if recommended %}
<div class="ph" style="margin-top:2.5rem;">
  <div><h1>✨ Sách được đề xuất</h1><p>Dựa trên đánh giá của cộng đồng</p></div>
  <a href="/recommendations/" class="btn btn-outline">Xem thêm →</a>
</div>
<div class="books-grid">
  {% for book in recommended %}
  <a class="book-card" href="/book/{{ book.id }}/" style="text-decoration:none;">
    <div class="book-cover">📖</div>
    <div class="book-info">
      <div class="book-title">{{ book.title }}</div>
      <div class="book-author">{{ book.author }}</div>
      {% if book.average_rating %}<div class="rb" style="margin-top:.3rem;">⭐ {{ book.average_rating }}</div>{% endif %}
      <div class="book-price">{{ book.price }}đ</div>
    </div>
  </a>
  {% endfor %}
</div>
{% endif %}

{% if not request.session.customer_id %}
<div style="text-align:center;margin-top:3rem;padding:3rem 2rem;background:var(--card);border-radius:var(--r);border:1px solid var(--border);">
  <div style="font-size:3rem;margin-bottom:1rem;">🎉</div>
  <h2 style="font-size:1.4rem;margin-bottom:.5rem;">Chưa có tài khoản?</h2>
  <p style="color:var(--muted);margin-bottom:1.5rem;">Đăng ký miễn phí để đặt hàng, theo dõi đơn và để lại đánh giá!</p>
  <div style="display:flex;gap:1rem;justify-content:center;flex-wrap:wrap;">
    <a href="/register/" class="btn btn-primary btn-lg">Đăng ký miễn phí</a>
    <a href="/login/" class="btn btn-secondary btn-lg">Đã có tài khoản</a>
  </div>
</div>
{% endif %}
{% endblock %}
""")

# ──────────────────────────────────────────────────────────────
# LOGIN
# ──────────────────────────────────────────────────────────────
w("login.html", """
{% extends "base.html" %}
{% block title %}Đăng nhập — BookStore{% endblock %}
{% block content %}
<div class="auth-wrap">
  <div class="auth-card">
    <div style="text-align:center;margin-bottom:1.75rem;">
      <div style="font-size:3rem;margin-bottom:.5rem;">📚</div>
      <h1>Đăng nhập</h1>
      <p class="sub">Nhập email của bạn để tiếp tục mua sắm</p>
    </div>
    {% if error %}
    <div class="alert alert-error">⚠️ {{ error }}</div>
    {% endif %}
    <form method="post">
      {% csrf_token %}
      <input type="hidden" name="next" value="{{ next }}">
      <div class="fg" style="margin-bottom:1.25rem;">
        <label>Địa chỉ Email</label>
        <input type="email" name="email" placeholder="example@email.com" required autofocus>
      </div>
      <button class="btn btn-primary" style="width:100%;padding:.75rem;font-size:1rem;" type="submit">
        Đăng nhập →
      </button>
    </form>
    <p style="text-align:center;margin-top:1.5rem;font-size:.88rem;color:var(--muted);">
      Chưa có tài khoản?
      <a href="/register/" style="color:var(--primary);font-weight:600;">Đăng ký miễn phí</a>
    </p>
    <hr style="margin:1.5rem 0;border:none;border-top:1px solid var(--border);">
    <p style="text-align:center;font-size:.82rem;color:var(--muted);">
      💡 <em>Hệ thống demo — đăng nhập bằng email đã đăng ký, không cần mật khẩu.</em>
    </p>
  </div>
</div>
{% endblock %}
""")

# ──────────────────────────────────────────────────────────────
# REGISTER
# ──────────────────────────────────────────────────────────────
w("register.html", """
{% extends "base.html" %}
{% block title %}Đăng ký — BookStore{% endblock %}
{% block content %}
<div class="auth-wrap">
  <div class="auth-card">
    <div style="text-align:center;margin-bottom:1.75rem;">
      <div style="font-size:3rem;margin-bottom:.5rem;">🎉</div>
      <h1>Tạo tài khoản</h1>
      <p class="sub">Đăng ký miễn phí để bắt đầu mua sắm</p>
    </div>
    {% if error %}
    <div class="alert alert-error">⚠️ {{ error }}</div>
    {% endif %}
    <form method="post">
      {% csrf_token %}
      <div class="fg" style="margin-bottom:1.1rem;">
        <label>Họ và tên</label>
        <input type="text" name="name" placeholder="Nguyễn Văn A" required autofocus>
      </div>
      <div class="fg" style="margin-bottom:1.5rem;">
        <label>Địa chỉ Email</label>
        <input type="email" name="email" placeholder="example@email.com" required>
      </div>
      <button class="btn btn-primary" style="width:100%;padding:.75rem;font-size:1rem;" type="submit">
        Tạo tài khoản →
      </button>
    </form>
    <p style="text-align:center;margin-top:1.5rem;font-size:.88rem;color:var(--muted);">
      Đã có tài khoản?
      <a href="/login/" style="color:var(--primary);font-weight:600;">Đăng nhập</a>
    </p>
  </div>
</div>
{% endblock %}
""")

# ──────────────────────────────────────────────────────────────
# SHOP
# ──────────────────────────────────────────────────────────────
w("shop.html", """
{% extends "base.html" %}
{% block title %}Cửa hàng — BookStore{% endblock %}
{% block content %}
<div class="ph">
  <div>
    <h1>🛍️ Cửa hàng sách</h1>
    <p>{{ books|length }} cuốn sách{% if query %} — kết quả tìm kiếm: "{{ query }}"{% endif %}</p>
  </div>
</div>
<form class="search-bar" method="get">
  <input type="text" name="q" value="{{ query }}" placeholder="Tìm kiếm sách, tác giả...">
  <button class="btn btn-primary" type="submit">🔍 Tìm</button>
  {% if query %}<a href="/shop/" class="btn btn-secondary">✕ Xóa</a>{% endif %}
</form>
{% if books %}
<div class="books-grid">
  {% for book in books %}
  <div class="book-card">
    <a href="/book/{{ book.id }}/" style="text-decoration:none;color:inherit;">
      <div class="book-cover">📖</div>
      <div class="book-info">
        <div class="book-title">{{ book.title }}</div>
        <div class="book-author">{{ book.author }}</div>
        <div class="book-price">{{ book.price }}đ</div>
        {% if book.stock is not None %}
        <div style="font-size:.78rem;{% if book.stock > 0 %}color:var(--success){% else %}color:var(--danger){% endif %};">
          {% if book.stock > 0 %}✓ Còn hàng ({{ book.stock }}){% else %}✗ Hết hàng{% endif %}
        </div>
        {% endif %}
      </div>
    </a>
    <div style="padding:.75rem 1rem;border-top:1px solid var(--border);">
      {% if request.session.customer_id %}
      <form method="post" action="/add-to-cart/{{ book.id }}/">
        {% csrf_token %}
        <input type="hidden" name="next" value="/shop/">
        <div style="display:flex;gap:.5rem;align-items:center;">
          <input type="number" name="quantity" value="1" min="1" max="{{ book.stock|default:99 }}"
                 style="width:60px;padding:.4rem .5rem;text-align:center;">
          <button class="btn btn-primary btn-sm" style="flex:1;"
                  {% if book.stock == 0 %}disabled style="opacity:.5;"{% endif %}>
            🛒 Thêm
          </button>
        </div>
      </form>
      {% else %}
      <a href="/login/?next=/shop/" class="btn btn-outline btn-sm"
         style="width:100%;justify-content:center;">Đăng nhập để mua</a>
      {% endif %}
    </div>
  </div>
  {% endfor %}
</div>
{% else %}
<div class="empty">
  <div class="ico">🔍</div>
  <p>Không tìm thấy sách nào{% if query %} với từ khóa "{{ query }}"{% endif %}.</p>
  {% if query %}<a href="/shop/" class="btn btn-outline" style="margin-top:1rem;">Xem tất cả sách</a>{% endif %}
</div>
{% endif %}
{% endblock %}
""")

# ──────────────────────────────────────────────────────────────
# BOOK DETAIL
# ──────────────────────────────────────────────────────────────
w("book_detail.html", """
{% extends "base.html" %}
{% block title %}{{ book.title }} — BookStore{% endblock %}
{% block content %}
<div style="margin-bottom:1.25rem;">
  <a href="/shop/" style="color:var(--muted);text-decoration:none;font-size:.9rem;">← Quay lại cửa hàng</a>
</div>

<div style="display:grid;grid-template-columns:260px 1fr;gap:2.5rem;margin-bottom:2rem;align-items:start;">
  <div>
    <div class="book-cover" style="border-radius:var(--r);height:320px;font-size:5rem;box-shadow:var(--shadow-md);">📖</div>
  </div>
  <div>
    <h1 style="font-size:1.9rem;font-weight:800;margin-bottom:.5rem;line-height:1.2;">{{ book.title }}</h1>
    <p style="color:var(--muted);font-size:1rem;margin-bottom:1rem;">
      Tác giả: <strong style="color:var(--text);">{{ book.author }}</strong>
    </p>
    {% if avg_rating %}
    <div class="rb" style="margin-bottom:1rem;font-size:.95rem;padding:.35rem .9rem;">
      ⭐ {{ avg_rating }} / 5 &nbsp;·&nbsp; {{ review_count }} đánh giá
    </div>
    {% endif %}
    <div style="font-size:2.2rem;font-weight:800;color:var(--primary);margin-bottom:1.5rem;">
      {{ book.price }}đ
    </div>
    <div style="margin-bottom:1.5rem;font-size:.9rem;">
      {% if book.stock > 0 %}
        <span style="color:var(--success);font-weight:600;">✓ Còn hàng</span>
        <span style="color:var(--muted);"> — {{ book.stock }} cuốn trong kho</span>
      {% else %}
        <span style="color:var(--danger);font-weight:600;">✗ Hết hàng</span>
      {% endif %}
    </div>

    {% if request.session.customer_id %}
    <form method="post" action="/add-to-cart/{{ book.id }}/"
          style="display:flex;gap:.75rem;align-items:center;flex-wrap:wrap;">
      {% csrf_token %}
      <input type="number" name="quantity" value="1" min="1"
             max="{{ book.stock|default:99 }}"
             style="width:80px;padding:.65rem .8rem;text-align:center;font-size:1rem;">
      <button class="btn btn-primary btn-lg"
              {% if book.stock == 0 %}disabled style="opacity:.5;"{% endif %}>
        🛒 Thêm vào giỏ hàng
      </button>
      <a href="/my-cart/" class="btn btn-outline btn-lg">Xem giỏ hàng</a>
    </form>
    {% else %}
    <div>
      <a href="/login/?next=/book/{{ book.id }}/" class="btn btn-primary btn-lg">
        Đăng nhập để mua hàng
      </a>
      <p style="font-size:.85rem;color:var(--muted);margin-top:.75rem;">
        Chưa có tài khoản?
        <a href="/register/" style="color:var(--primary);font-weight:600;">Đăng ký miễn phí</a>
      </p>
    </div>
    {% endif %}
  </div>
</div>

{% comment %}-- REVIEWS --{% endcomment %}
<div class="card">
  <div class="card-title">⭐ Đánh giá & Nhận xét{% if review_count %} ({{ review_count }}){% endif %}</div>

  {% if reviews %}
  <div>
    {% for r in reviews %}
    <div class="rev-item">
      <div class="rev-hd">
        <span style="font-weight:600;font-size:.9rem;">Khách hàng #{{ r.customer_id }}</span>
        <span class="stars" style="font-size:1rem;">
          {% for i in "12345" %}{% if forloop.counter <= r.rating %}★{% else %}☆{% endif %}{% endfor %}
        </span>
      </div>
      {% if r.comment %}
      <p style="font-size:.9rem;color:var(--text);margin-top:.4rem;line-height:1.6;">{{ r.comment }}</p>
      {% endif %}
    </div>
    {% endfor %}
  </div>
  {% else %}
  <div class="empty" style="padding:1.5rem 0;">
    <p>Chưa có đánh giá nào. Hãy là người đầu tiên nhận xét!</p>
  </div>
  {% endif %}

  {% if request.session.customer_id and not user_already_reviewed %}
  <div style="margin-top:1.5rem;padding-top:1.5rem;border-top:1px solid var(--border);">
    <h3 style="font-size:1rem;font-weight:700;margin-bottom:1.1rem;">✍️ Viết đánh giá của bạn</h3>
    <form method="post">
      {% csrf_token %}
      <div class="fg" style="margin-bottom:1rem;max-width:260px;">
        <label>Số sao</label>
        <select name="rating">
          <option value="5">★★★★★ — Tuyệt vời</option>
          <option value="4">★★★★☆ — Tốt</option>
          <option value="3">★★★☆☆ — Bình thường</option>
          <option value="2">★★☆☆☆ — Không tốt</option>
          <option value="1">★☆☆☆☆ — Tệ</option>
        </select>
      </div>
      <div class="fg" style="margin-bottom:1.25rem;">
        <label>Nhận xét</label>
        <textarea name="comment" rows="3"
          placeholder="Chia sẻ cảm nhận của bạn về cuốn sách này..."></textarea>
      </div>
      <button class="btn btn-primary" type="submit">Gửi đánh giá</button>
    </form>
  </div>
  {% elif user_already_reviewed %}
  <div class="alert alert-success" style="margin-top:1rem;">✓ Bạn đã đánh giá cuốn sách này rồi.</div>
  {% elif not request.session.customer_id %}
  <div style="margin-top:1.25rem;padding:1rem;background:var(--bg);border-radius:8px;text-align:center;">
    <p style="color:var(--muted);font-size:.9rem;">
      <a href="/login/?next=/book/{{ book.id }}/"
         style="color:var(--primary);font-weight:600;">Đăng nhập</a>
      để viết đánh giá.
    </p>
  </div>
  {% endif %}
</div>

<style>
@media(max-width:640px){
  div[style*="grid-template-columns:260px"]{grid-template-columns:1fr!important;}
}
</style>
{% endblock %}
""")

# ──────────────────────────────────────────────────────────────
# MY CART
# ──────────────────────────────────────────────────────────────
w("my_cart.html", """
{% extends "base.html" %}
{% block title %}Giỏ hàng — BookStore{% endblock %}
{% block content %}
<div class="ph">
  <div><h1>🛒 Giỏ hàng của bạn</h1><p>{{ items|length }} sản phẩm</p></div>
  <a href="/shop/" class="btn btn-outline">← Tiếp tục mua sắm</a>
</div>
{% if error %}<div class="alert alert-error">⚠️ {{ error }}</div>{% endif %}

{% if items %}
<div class="two-col">
  <div>
    {% for item in items %}
    <div class="card" style="margin-bottom:.75rem;padding:1.25rem;">
      <div style="display:flex;gap:1.25rem;align-items:center;">
        <div style="width:72px;height:72px;background:linear-gradient(135deg,#e0e7ff,#c7d2fe);
                    border-radius:8px;display:flex;align-items:center;justify-content:center;
                    font-size:2rem;flex-shrink:0;">📖</div>
        <div style="flex:1;min-width:0;">
          <div style="font-weight:700;font-size:.95rem;margin-bottom:.2rem;">{{ item.book.title }}</div>
          <div style="font-size:.82rem;color:var(--muted);margin-bottom:.5rem;">{{ item.book.author }}</div>
          <div style="font-size:.9rem;">
            <span style="color:var(--primary);font-weight:600;">{{ item.book.price }}đ</span>
            <span style="color:var(--muted);"> × {{ item.quantity }}</span>
            <span style="font-weight:700;margin-left:.5rem;">= {{ item.subtotal }}đ</span>
          </div>
        </div>
        <form method="post" action="/remove-from-cart/{{ item.id }}/">
          {% csrf_token %}
          <button class="btn btn-danger btn-sm" type="submit" title="Xóa">🗑</button>
        </form>
      </div>
    </div>
    {% endfor %}
  </div>

  <div>
    <div class="card" style="position:sticky;top:80px;">
      <div class="card-title">💰 Tóm tắt đơn hàng</div>
      <div style="display:flex;justify-content:space-between;margin-bottom:.6rem;font-size:.9rem;">
        <span style="color:var(--muted);">Tạm tính ({{ items|length }} sản phẩm)</span>
        <span>{{ total }}đ</span>
      </div>
      <div style="display:flex;justify-content:space-between;margin-bottom:1rem;font-size:.9rem;">
        <span style="color:var(--muted);">Phí vận chuyển</span>
        <span style="color:var(--success);font-weight:600;">Miễn phí</span>
      </div>
      <div style="border-top:2px solid var(--border);padding-top:1rem;
                  display:flex;justify-content:space-between;font-weight:800;font-size:1.15rem;">
        <span>Tổng cộng</span>
        <span style="color:var(--primary);">{{ total }}đ</span>
      </div>
      <a href="/checkout/" class="btn btn-success btn-lg"
         style="width:100%;justify-content:center;margin-top:1.25rem;">
        Đặt hàng ngay →
      </a>
    </div>
  </div>
</div>
{% else %}
<div class="empty">
  <div class="ico">🛒</div>
  <p>Giỏ hàng của bạn đang trống.</p>
  <a href="/shop/" class="btn btn-primary" style="margin-top:1rem;">Đi mua sắm ngay</a>
</div>
{% endif %}
{% endblock %}
""")

# ──────────────────────────────────────────────────────────────
# CHECKOUT
# ──────────────────────────────────────────────────────────────
w("checkout.html", """
{% extends "base.html" %}
{% block title %}Đặt hàng — BookStore{% endblock %}
{% block content %}
<div class="ph">
  <div><h1>📋 Xác nhận đơn hàng</h1><p>Kiểm tra thông tin trước khi thanh toán</p></div>
  <a href="/my-cart/" class="btn btn-secondary">← Quay lại giỏ hàng</a>
</div>
{% if error %}<div class="alert alert-error">⚠️ {{ error }}</div>{% endif %}

<div class="two-col">
  <div>
    <div class="card">
      <div class="card-title">📦 Sản phẩm ({{ items|length }})</div>
      {% for item in items %}
      <div style="display:flex;gap:1rem;align-items:center;
                  padding:.75rem 0;border-bottom:1px solid var(--border);">
        <div style="width:48px;height:48px;background:linear-gradient(135deg,#e0e7ff,#c7d2fe);
                    border-radius:6px;display:flex;align-items:center;justify-content:center;
                    font-size:1.5rem;flex-shrink:0;">📖</div>
        <div style="flex:1;">
          <div style="font-weight:600;font-size:.9rem;">{{ item.book.title }}</div>
          <div style="font-size:.82rem;color:var(--muted);">{{ item.book.author }}</div>
          <div style="font-size:.85rem;margin-top:.2rem;">
            {{ item.book.price }}đ × {{ item.quantity }} =
            <strong>{{ item.subtotal }}đ</strong>
          </div>
        </div>
      </div>
      {% endfor %}
      <div style="display:flex;justify-content:space-between;font-weight:800;
                  font-size:1.1rem;padding-top:.85rem;color:var(--primary);">
        <span>Tổng cộng</span><span>{{ total }}đ</span>
      </div>
    </div>

    <form method="post">
      {% csrf_token %}
      <div class="card">
        <div class="card-title">🚚 Thông tin giao hàng</div>
        <div class="fg" style="margin-bottom:1.25rem;">
          <label>Địa chỉ nhận hàng</label>
          <textarea name="shipping_address" rows="3"
            placeholder="Số nhà, tên đường, phường/xã, quận/huyện, tỉnh/thành phố..."
            required></textarea>
        </div>
        <div class="fg" style="margin-bottom:1.5rem;">
          <label>Phương thức thanh toán</label>
          <select name="payment_method">
            <option value="cash">💵 Tiền mặt khi nhận hàng (COD)</option>
            <option value="bank_transfer">🏦 Chuyển khoản ngân hàng</option>
            <option value="credit_card">💳 Thẻ tín dụng / ghi nợ</option>
          </select>
        </div>
        <button class="btn btn-success btn-lg"
                style="width:100%;padding:.85rem;font-size:1rem;" type="submit">
          ✓ Xác nhận đặt hàng — {{ total }}đ
        </button>
      </div>
    </form>
  </div>

  <div>
    <div class="card" style="position:sticky;top:80px;">
      <div class="card-title">💰 Thanh toán</div>
      <div style="font-size:.9rem;color:var(--muted);margin-bottom:.4rem;">Tổng tiền hàng</div>
      <div style="font-size:1.6rem;font-weight:800;color:var(--primary);margin-bottom:1.25rem;">
        {{ total }}đ
      </div>
      <div class="alert alert-success" style="font-size:.82rem;margin-bottom:.75rem;">
        🚚 Miễn phí vận chuyển cho tất cả đơn hàng
      </div>
      <div class="alert alert-warning" style="font-size:.82rem;">
        ⏱️ Đơn sẽ được xử lý trong 1–2 ngày làm việc
      </div>
    </div>
  </div>
</div>
{% endblock %}
""")

# ──────────────────────────────────────────────────────────────
# ORDER SUCCESS
# ──────────────────────────────────────────────────────────────
w("order_success.html", """
{% extends "base.html" %}
{% block title %}Đặt hàng thành công — BookStore{% endblock %}
{% block content %}
<div style="max-width:560px;margin:4rem auto;text-align:center;">
  <div style="font-size:5rem;margin-bottom:1rem;">🎉</div>
  <h1 style="font-size:2rem;font-weight:800;margin-bottom:.75rem;color:var(--success);">
    Đặt hàng thành công!
  </h1>
  <p style="color:var(--muted);font-size:1rem;margin-bottom:2.5rem;">
    Cảm ơn bạn đã mua hàng tại BookStore.<br>Đơn hàng của bạn đang được xử lý.
  </p>
  <div class="card" style="text-align:left;margin-bottom:2rem;">
    <div class="card-title">📋 Chi tiết đơn hàng</div>
    <div style="display:flex;justify-content:space-between;
                padding:.6rem 0;border-bottom:1px solid var(--border);font-size:.9rem;">
      <span style="color:var(--muted);">Mã đơn hàng</span>
      <span style="font-weight:700;">#{{ order.id }}</span>
    </div>
    <div style="display:flex;justify-content:space-between;
                padding:.6rem 0;border-bottom:1px solid var(--border);font-size:.9rem;">
      <span style="color:var(--muted);">Trạng thái</span>
      <span class="tag s-{{ order.status|default:'pending' }}">
        {{ order.status|default:"pending"|capfirst }}
      </span>
    </div>
    <div style="display:flex;justify-content:space-between;
                padding:.6rem 0;border-bottom:1px solid var(--border);font-size:.9rem;">
      <span style="color:var(--muted);">Tổng tiền</span>
      <span style="font-weight:800;color:var(--primary);">{{ order.total_price }}đ</span>
    </div>
    {% if order.shipping_address %}
    <div style="display:flex;justify-content:space-between;padding:.6rem 0;font-size:.9rem;">
      <span style="color:var(--muted);">Giao đến</span>
      <span style="max-width:260px;text-align:right;">{{ order.shipping_address }}</span>
    </div>
    {% endif %}
  </div>
  <div style="display:flex;gap:1rem;justify-content:center;flex-wrap:wrap;">
    <a href="/my-orders/" class="btn btn-primary btn-lg">📦 Theo dõi đơn hàng</a>
    <a href="/shop/" class="btn btn-secondary btn-lg">Tiếp tục mua sắm</a>
  </div>
</div>
{% endblock %}
""")

# ──────────────────────────────────────────────────────────────
# MY ORDERS
# ──────────────────────────────────────────────────────────────
w("my_orders.html", """
{% extends "base.html" %}
{% block title %}Đơn hàng của tôi — BookStore{% endblock %}
{% block content %}
<div class="ph">
  <div><h1>📦 Đơn hàng của tôi</h1><p>{{ orders|length }} đơn hàng</p></div>
  <a href="/shop/" class="btn btn-outline">Mua thêm sách</a>
</div>
{% if orders %}
  {% for order in orders %}
  <div class="card" style="margin-bottom:1.25rem;">
    <div style="display:flex;justify-content:space-between;align-items:flex-start;
                flex-wrap:wrap;gap:.75rem;margin-bottom:1.1rem;">
      <div>
        <div style="font-weight:700;font-size:1rem;">Đơn hàng #{{ order.id }}</div>
        <div style="font-size:.82rem;color:var(--muted);margin-top:.2rem;">
          {{ order.created_at|default:"" }}
        </div>
      </div>
      <div style="display:flex;gap:.75rem;align-items:center;flex-wrap:wrap;">
        <span class="tag s-{{ order.status|default:'pending' }}">
          {{ order.status|default:"pending"|capfirst }}
        </span>
        <span style="font-weight:800;font-size:1.05rem;color:var(--primary);">
          {{ order.total_price }}đ
        </span>
      </div>
    </div>
    <div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));
                gap:1rem;font-size:.85rem;">
      <div>
        <div style="font-weight:600;color:var(--muted);margin-bottom:.3rem;
                    text-transform:uppercase;font-size:.73rem;letter-spacing:.4px;">Địa chỉ</div>
        <div>{{ order.shipping_address|default:"—" }}</div>
      </div>
      <div>
        <div style="font-weight:600;color:var(--muted);margin-bottom:.3rem;
                    text-transform:uppercase;font-size:.73rem;letter-spacing:.4px;">Thanh toán</div>
        <div>
          {% if order.payment %}
            <span class="tag {% if order.payment.status == 'completed' %}tag-green{% elif order.payment.status == 'failed' %}tag-red{% else %}tag-yellow{% endif %}">
              {{ order.payment.status }}
            </span>
            — {{ order.payment.method }}
          {% else %}
            {{ order.payment_method|default:"COD" }}
          {% endif %}
        </div>
      </div>
      <div>
        <div style="font-weight:600;color:var(--muted);margin-bottom:.3rem;
                    text-transform:uppercase;font-size:.73rem;letter-spacing:.4px;">Vận chuyển</div>
        {% if order.shipment %}
          <span class="tag tag-blue">{{ order.shipment.status }}</span>
          {% if order.shipment.tracking_number %}
          <div style="margin-top:.3rem;font-size:.78rem;color:var(--muted);">
            Tracking: {{ order.shipment.tracking_number }}
          </div>
          {% endif %}
        {% else %}
          <span style="color:var(--muted);">Chưa có thông tin</span>
        {% endif %}
      </div>
    </div>
  </div>
  {% endfor %}
{% else %}
<div class="empty">
  <div class="ico">📦</div>
  <p>Bạn chưa có đơn hàng nào.</p>
  <a href="/shop/" class="btn btn-primary" style="margin-top:1rem;">Bắt đầu mua sắm</a>
</div>
{% endif %}
{% endblock %}
""")

# ──────────────────────────────────────────────────────────────
# RECOMMENDATIONS
# ──────────────────────────────────────────────────────────────
w("recommendations.html", """
{% extends "base.html" %}
{% block title %}Gợi ý sách — BookStore{% endblock %}
{% block content %}
<div class="ph">
  <div><h1>✨ Sách được gợi ý</h1><p>Top sách được đánh giá cao nhất bởi cộng đồng</p></div>
  <form method="get" style="display:flex;gap:.5rem;align-items:center;">
    <label style="font-size:.85rem;color:var(--muted);white-space:nowrap;">Hiển thị top</label>
    <select name="limit" onchange="this.form.submit()"
            style="padding:.4rem .6rem;border:1px solid var(--border);border-radius:8px;
                   font-family:inherit;width:auto;">
      <option value="5"  {% if request.GET.limit == '5'  or not request.GET.limit %}selected{% endif %}>5</option>
      <option value="10" {% if request.GET.limit == '10' %}selected{% endif %}>10</option>
      <option value="20" {% if request.GET.limit == '20' %}selected{% endif %}>20</option>
    </select>
  </form>
</div>
{% if error %}<div class="alert alert-error">⚠️ {{ error }}</div>{% endif %}
{% if books %}
<div class="books-grid">
  {% for book in books %}
  <a class="book-card" href="/book/{{ book.id }}/" style="text-decoration:none;">
    <div class="book-cover" style="position:relative;">
      📖
      <div style="position:absolute;top:8px;left:8px;background:var(--warning);
                  color:#fff;border-radius:6px;padding:.2rem .55rem;
                  font-size:.75rem;font-weight:700;">#{{ forloop.counter }}</div>
    </div>
    <div class="book-info">
      <div class="book-title">{{ book.title }}</div>
      <div class="book-author">{{ book.author }}</div>
      {% if book.average_rating %}
      <div class="rb" style="margin-top:.25rem;">⭐ {{ book.average_rating|floatformat:1 }}</div>
      {% endif %}
      <div class="book-price">{{ book.price }}đ</div>
    </div>
  </a>
  {% endfor %}
</div>
{% else %}
<div class="empty">
  <div class="ico">✨</div>
  <p>Chưa có dữ liệu gợi ý. Hãy thêm sách và đánh giá trước.</p>
  <a href="/shop/" class="btn btn-primary" style="margin-top:1rem;">Xem cửa hàng</a>
</div>
{% endif %}
{% endblock %}
""")

print("\nAll templates written successfully!")
