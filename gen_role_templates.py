# -*- coding: utf-8 -*-
"""Generate all role-based templates with proper UTF-8 encoding."""
import os

TDIR = r"c:\bookstore-microservice\api-gateway\templates"

def w(name, content):
    path = os.path.join(TDIR, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.lstrip("\n"))
    print(f"  OK: {name}")

# ─── base.html (role-aware navbar) ────────────────────────────────────────────
w("base.html", """<!doctype html>
<html lang="vi">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>{% block title %}BookStore{% endblock %}</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet"/>
<style>
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{
  --primary:#4f46e5;--primary-dark:#3730a3;--primary-light:#e0e7ff;
  --accent:#06b6d4;--danger:#ef4444;--danger-light:#fee2e2;
  --success:#10b981;--success-light:#d1fae5;
  --warning:#f59e0b;--warning-light:#fef3c7;
  --bg:#f8fafc;--card:#fff;--border:#e2e8f0;
  --text:#1e293b;--muted:#64748b;
  --shadow:0 1px 3px rgba(0,0,0,.08);--shadow-md:0 4px 6px -1px rgba(0,0,0,.1);
  --r:12px
}
body{font-family:"Inter",sans-serif;background:var(--bg);color:var(--text);min-height:100vh}
nav{background:linear-gradient(135deg,var(--primary),var(--primary-dark));
  padding:0 1.5rem;display:flex;align-items:center;height:64px;
  box-shadow:var(--shadow-md);position:sticky;top:0;z-index:100;gap:.25rem}
.brand{color:#fff;font-size:1.2rem;font-weight:800;text-decoration:none;
  display:flex;align-items:center;gap:.4rem;margin-right:.75rem;white-space:nowrap}
/* staff portal nav */
nav.nav-staff{background:linear-gradient(135deg,#0f766e,#0d9488)}
/* manager portal nav */
nav.nav-manager{background:linear-gradient(135deg,#7c3aed,#6d28d9)}
nav a{color:rgba(255,255,255,.85);text-decoration:none;font-size:.875rem;
  font-weight:500;padding:.4rem .75rem;border-radius:8px;
  transition:background .18s,color .18s;white-space:nowrap}
nav a:hover,nav a.active{background:rgba(255,255,255,.18);color:#fff}
.spacer{flex:1}
.sep{width:1px;height:22px;background:rgba(255,255,255,.22);margin:0 .4rem;flex-shrink:0}
.nav-greeting{color:rgba(255,255,255,.95);font-size:.85rem;font-weight:600;
  padding:.35rem .6rem;white-space:nowrap}
.role-badge{background:rgba(255,255,255,.2);color:#fff;padding:.2rem .6rem;
  border-radius:20px;font-size:.75rem;font-weight:700;text-transform:uppercase;
  letter-spacing:.5px;white-space:nowrap}
.btn-nav-login{background:transparent;color:rgba(255,255,255,.9);
  border:1px solid rgba(255,255,255,.4);padding:.35rem .9rem;border-radius:8px;
  font-size:.85rem;font-weight:500;text-decoration:none;transition:background .18s}
.btn-nav-login:hover{background:rgba(255,255,255,.12)}
.btn-nav-register{background:rgba(255,255,255,.18);color:#fff;
  border:1px solid rgba(255,255,255,.3);padding:.35rem .9rem;border-radius:8px;
  font-size:.85rem;font-weight:600;text-decoration:none;transition:background .18s}
.btn-nav-register:hover{background:rgba(255,255,255,.28)}
main{max-width:1200px;margin:0 auto;padding:2rem 1.5rem}
.ph{margin-bottom:1.75rem;display:flex;align-items:center;
  justify-content:space-between;flex-wrap:wrap;gap:1rem}
.ph h1{font-size:1.6rem;font-weight:700;display:flex;align-items:center;gap:.5rem}
.ph p{color:var(--muted);font-size:.9rem;margin-top:.25rem}
.card{background:var(--card);border:1px solid var(--border);border-radius:var(--r);
  box-shadow:var(--shadow);padding:1.5rem;margin-bottom:1.5rem}
.card-title{font-size:1rem;font-weight:600;margin-bottom:1.2rem;
  display:flex;align-items:center;gap:.5rem}
.fg{display:flex;flex-direction:column;gap:.35rem;margin-bottom:1rem}
.fgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:1rem}
label{font-size:.78rem;font-weight:600;color:var(--muted);
  text-transform:uppercase;letter-spacing:.5px}
input,select,textarea{padding:.6rem .85rem;border:1px solid var(--border);
  border-radius:8px;font-size:.9rem;font-family:inherit;outline:none;
  transition:border .2s,box-shadow .2s;background:#fff;width:100%}
textarea{resize:vertical;min-height:80px}
input:focus,select:focus,textarea:focus{
  border-color:var(--primary);box-shadow:0 0 0 3px var(--primary-light)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:.4rem;
  padding:.6rem 1.2rem;border:none;border-radius:8px;font-size:.88rem;
  font-weight:600;cursor:pointer;text-decoration:none;
  transition:opacity .2s,transform .1s;font-family:inherit}
.btn:active{transform:scale(.97)}
.btn-primary{background:var(--primary);color:#fff}.btn-primary:hover{opacity:.88}
.btn-danger{background:var(--danger);color:#fff}.btn-danger:hover{opacity:.88}
.btn-success{background:var(--success);color:#fff}.btn-success:hover{opacity:.88}
.btn-teal{background:#0f766e;color:#fff}.btn-teal:hover{opacity:.88}
.btn-purple{background:#7c3aed;color:#fff}.btn-purple:hover{opacity:.88}
.btn-sm{padding:.35rem .75rem;font-size:.8rem}
.btn-lg{padding:.75rem 2rem;font-size:1rem}
.btn-outline{background:transparent;border:1.5px solid var(--primary);color:var(--primary)}
.btn-outline:hover{background:var(--primary-light)}
.btn-secondary{background:#f1f5f9;color:var(--text);border:1px solid var(--border)}
.btn-secondary:hover{background:#e2e8f0}
.btn-white{background:#fff;color:var(--primary)}.btn-white:hover{background:#ede9fe}
.tw{overflow-x:auto}
table{width:100%;border-collapse:collapse;font-size:.9rem}
thead tr{background:var(--bg);border-bottom:2px solid var(--border)}
thead th{padding:.75rem 1rem;text-align:left;font-size:.78rem;font-weight:600;
  text-transform:uppercase;letter-spacing:.5px;color:var(--muted)}
tbody tr{border-bottom:1px solid var(--border);transition:background .15s}
tbody tr:last-child{border-bottom:none}
tbody tr:hover{background:#f1f5f9}
td{padding:.8rem 1rem;vertical-align:middle}
.alert{padding:.85rem 1.1rem;border-radius:8px;font-size:.88rem;font-weight:500;
  margin-bottom:1.25rem;display:flex;align-items:center;gap:.6rem}
.alert-error{background:var(--danger-light);color:#b91c1c;border:1px solid #fca5a5}
.alert-success{background:var(--success-light);color:#065f46;border:1px solid #6ee7b7}
.alert-warning{background:var(--warning-light);color:#92400e;border:1px solid #fcd34d}
.empty{text-align:center;padding:3rem 1rem;color:var(--muted)}
.tag{display:inline-block;padding:.2rem .6rem;border-radius:6px;font-size:.78rem;font-weight:600}
.tag-blue{background:var(--primary-light);color:var(--primary-dark)}
.tag-green{background:var(--success-light);color:#065f46}
.tag-red{background:var(--danger-light);color:#b91c1c}
.tag-yellow{background:var(--warning-light);color:#92400e}
.tag-teal{background:#ccfbf1;color:#0f766e}
.stats{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:1rem;margin-bottom:1.75rem}
.stat-card{background:var(--card);border:1px solid var(--border);border-radius:var(--r);
  padding:1.25rem 1.5rem;box-shadow:var(--shadow)}
.stat-label{font-size:.75rem;font-weight:600;text-transform:uppercase;
  letter-spacing:.5px;color:var(--muted);margin-bottom:.4rem}
.stat-value{font-size:2rem;font-weight:700;color:var(--primary);line-height:1}
.stat-value.teal{color:#0f766e}
.stat-value.purple{color:#7c3aed}
.stat-value.green{color:var(--success)}
.books-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:1.25rem}
.book-card{background:var(--card);border:1px solid var(--border);border-radius:var(--r);
  box-shadow:var(--shadow);overflow:hidden;transition:transform .2s,box-shadow .2s;
  display:flex;flex-direction:column;color:inherit}
.book-card:hover{transform:translateY(-4px);box-shadow:var(--shadow-md)}
.book-cover{background:linear-gradient(135deg,#e0e7ff,#c7d2fe);height:170px;
  display:flex;align-items:center;justify-content:center;font-size:3.5rem;position:relative}
.book-info{padding:1rem;flex:1;display:flex;flex-direction:column;gap:.3rem}
.book-title{font-weight:700;font-size:.92rem;line-height:1.3}
.book-author{font-size:.8rem;color:var(--muted)}
.book-price{font-size:1.05rem;font-weight:700;color:var(--primary);margin-top:auto;padding-top:.5rem}
.search-bar{display:flex;gap:.75rem;margin-bottom:1.5rem}
.search-bar input{flex:1;padding:.7rem 1rem;border:1.5px solid var(--border);
  border-radius:10px;font-size:.95rem;width:auto}
.hero{background:linear-gradient(135deg,var(--primary),var(--primary-dark) 55%,#312e81);
  border-radius:var(--r);padding:4rem 2.5rem;text-align:center;color:#fff;
  margin-bottom:2.5rem;position:relative;overflow:hidden}
.hero h1{font-size:2.4rem;font-weight:800;margin-bottom:1rem}
.hero p{font-size:1.05rem;opacity:.9;margin-bottom:2rem}
.hero-btns{display:flex;gap:1rem;justify-content:center;flex-wrap:wrap}
.stars{color:#f59e0b}
.rb{display:inline-flex;align-items:center;gap:.3rem;background:var(--warning-light);
  color:#92400e;padding:.2rem .6rem;border-radius:6px;font-size:.82rem;font-weight:600}
.rev-item{border-bottom:1px solid var(--border);padding:1.1rem 0}
.rev-item:last-child{border-bottom:none}
.rev-hd{display:flex;justify-content:space-between;align-items:center;margin-bottom:.4rem}
.s-pending{background:#fef3c7;color:#92400e}
.s-processing{background:#dbeafe;color:#1e40af}
.s-shipped{background:#ede9fe;color:#6d28d9}
.s-delivered{background:#d1fae5;color:#065f46}
.s-cancelled{background:var(--danger-light);color:#b91c1c}
.two-col{display:grid;grid-template-columns:1fr 300px;gap:1.5rem;align-items:start}
.auth-wrap{min-height:calc(100vh - 64px);display:flex;align-items:center;
  justify-content:center;padding:2rem 1rem}
.auth-card{background:var(--card);border:1px solid var(--border);
  border-radius:var(--r);box-shadow:var(--shadow-md);padding:2.5rem;
  width:100%;max-width:480px}
.auth-card h1{font-size:1.6rem;font-weight:800;margin-bottom:.4rem}
.auth-card .sub{color:var(--muted);font-size:.9rem;margin-bottom:2rem}
.role-tabs{display:flex;gap:.5rem;margin-bottom:1.75rem;
  background:#f1f5f9;padding:.35rem;border-radius:10px}
.role-tab{flex:1;padding:.55rem .5rem;border:none;border-radius:8px;font-size:.85rem;
  font-weight:600;cursor:pointer;transition:background .18s,color .18s;
  background:transparent;color:var(--muted);font-family:inherit;text-align:center}
.role-tab.active{background:#fff;color:var(--text);box-shadow:var(--shadow)}
.sidebar-menu{display:flex;flex-direction:column;gap:.25rem}
.sidebar-menu a{display:flex;align-items:center;gap:.6rem;padding:.65rem .9rem;
  border-radius:8px;text-decoration:none;color:var(--text);font-size:.9rem;
  font-weight:500;transition:background .15s}
.sidebar-menu a:hover{background:#f1f5f9}
.sidebar-menu a.active{background:var(--primary-light);color:var(--primary-dark);font-weight:600}
.portal-layout{display:grid;grid-template-columns:220px 1fr;gap:1.5rem;align-items:start}
.portal-sidebar{background:var(--card);border:1px solid var(--border);
  border-radius:var(--r);box-shadow:var(--shadow);padding:1.25rem;position:sticky;top:80px}
.portal-sidebar .sidebar-brand{font-weight:700;font-size:.95rem;
  padding:.5rem .5rem 1rem;border-bottom:1px solid var(--border);margin-bottom:.75rem;
  display:flex;align-items:center;gap:.5rem}
.stock-badge{display:inline-block;padding:.15rem .55rem;border-radius:6px;font-size:.78rem;font-weight:700}
.stock-ok{background:var(--success-light);color:#065f46}
.stock-low{background:var(--warning-light);color:#92400e}
.stock-out{background:var(--danger-light);color:#b91c1c}
@media(max-width:900px){.portal-layout{grid-template-columns:1fr}}
@media(max-width:768px){
  .hero h1{font-size:1.7rem}
  .two-col{grid-template-columns:1fr}
  .books-grid{grid-template-columns:repeat(auto-fill,minmax(150px,1fr))}
}
</style>
</head>
<body>
{% if request.session.role == 'staff' %}
<nav class="nav-staff">
  <a class="brand" href="/staff-dashboard/">🏪 Staff Portal</a>
  <a href="/staff-dashboard/" {% if request.path == '/staff-dashboard/' %}class="active"{% endif %}>📊 Tổng quan</a>
  <a href="/staff-portal/books/" {% if '/staff-portal/books' in request.path %}class="active"{% endif %}>📚 Kho sách</a>
  <a href="/staff-portal/orders/" {% if '/staff-portal/orders' in request.path %}class="active"{% endif %}>📦 Đơn hàng</a>
  <a href="/staff-portal/shipments/" {% if '/staff-portal/shipments' in request.path %}class="active"{% endif %}>🚚 Vận chuyển</a>
  <span class="spacer"></span>
  <span class="role-badge">{{ request.session.staff_role|upper }}</span>
  <span class="nav-greeting">{{ request.session.staff_name }}</span>
  <a href="/" style="color:rgba(255,255,255,.7);font-size:.8rem">Trang chủ</a>
  <a href="/logout/" class="btn-nav-login">Đăng xuất</a>
</nav>
{% elif request.session.role == 'manager' %}
<nav class="nav-manager">
  <a class="brand" href="/manager-dashboard/">👔 Manager Portal</a>
  <a href="/manager-dashboard/" {% if request.path == '/manager-dashboard/' %}class="active"{% endif %}>📊 Dashboard</a>
  <a href="/manager-portal/books/" {% if '/manager-portal/books' in request.path %}class="active"{% endif %}>📚 Sách</a>
  <a href="/manager-portal/staff/" {% if '/manager-portal/staff' in request.path %}class="active"{% endif %}>👥 Nhân viên</a>
  <a href="/manager-portal/orders/" {% if '/manager-portal/orders' in request.path %}class="active"{% endif %}>📋 Đơn hàng</a>
  <a href="/manager-portal/catalog/" {% if '/manager-portal/catalog' in request.path %}class="active"{% endif %}>🏷️ Danh mục</a>
  <span class="spacer"></span>
  <span class="role-badge">{{ request.session.manager_dept }}</span>
  <span class="nav-greeting">{{ request.session.manager_name }}</span>
  <a href="/" style="color:rgba(255,255,255,.7);font-size:.8rem">Trang chủ</a>
  <a href="/logout/" class="btn-nav-login">Đăng xuất</a>
</nav>
{% else %}
<nav>
  <a class="brand" href="/">📚 BookStore</a>
  <a href="/shop/" {% if request.path == '/shop/' %}class="active"{% endif %}>🛍️ Cửa hàng</a>
  <a href="/recommendations/" {% if request.path == '/recommendations/' %}class="active"{% endif %}>✨ Gợi ý</a>
  <span class="spacer"></span>
  {% if request.session.customer_id %}
    <span class="nav-greeting">Xin chào, {{ request.session.customer_name }}!</span>
    <a href="/my-cart/" {% if request.path == '/my-cart/' %}class="active"{% endif %}>🛒 Giỏ hàng</a>
    <a href="/my-orders/" {% if request.path == '/my-orders/' %}class="active"{% endif %}>📦 Đơn hàng</a>
    <span class="sep"></span>
    <a href="/logout/" class="btn-nav-login">Đăng xuất</a>
  {% else %}
    <a href="/login/" class="btn-nav-login">Đăng nhập</a>
    <a href="/register/" class="btn-nav-register">Đăng ký</a>
  {% endif %}
  <span class="sep"></span>
  <a href="/books/" style="color:rgba(255,255,255,.55);font-size:.8rem">⚙️ Admin</a>
</nav>
{% endif %}
<main>{% block content %}{% endblock %}</main>
</body>
</html>
""")

# ─── login.html (role selector) ───────────────────────────────────────────────
w("login.html", """{% extends "base.html" %}
{% block title %}Đăng nhập — BookStore{% endblock %}
{% block content %}
<div class="auth-wrap">
  <div class="auth-card">
    <h1>Đăng nhập</h1>
    <p class="sub">Chọn vai trò và nhập email để tiếp tục</p>

    {% if error %}
    <div class="alert alert-error">⚠️ {{ error }}</div>
    {% endif %}

    <form method="post" id="login-form">
      {% csrf_token %}
      <input type="hidden" name="next" value="{{ next }}">
      <input type="hidden" name="role" id="role-input" value="customer">

      <div class="role-tabs">
        <button type="button" class="role-tab active" data-role="customer" onclick="setRole(this)">
          🛍️ Khách hàng
        </button>
        <button type="button" class="role-tab" data-role="staff" onclick="setRole(this)">
          🏪 Nhân viên
        </button>
        <button type="button" class="role-tab" data-role="manager" onclick="setRole(this)">
          👔 Quản lý
        </button>
      </div>

      <div id="role-hint" class="alert alert-warning" style="margin-bottom:1.25rem">
        💡 Đăng nhập với tư cách <strong>Khách hàng</strong> để mua sắm sách.
      </div>

      <div class="fg">
        <label>Địa chỉ Email</label>
        <input type="email" name="email" required autofocus placeholder="Nhập email của bạn...">
      </div>

      <button type="submit" class="btn btn-primary" id="login-btn"
        style="width:100%;padding:.75rem;font-size:1rem;margin-top:.5rem">
        Đăng nhập →
      </button>
    </form>

    <p style="text-align:center;margin-top:1.5rem;font-size:.9rem;color:var(--muted)">
      Chưa có tài khoản?
      <a href="/register/" style="color:var(--primary);font-weight:600">Đăng ký ngay</a>
    </p>

    <div style="margin-top:1.5rem;padding:1rem;background:#f8fafc;border-radius:8px;
      border:1px solid var(--border);font-size:.8rem;color:var(--muted)">
      💡 <strong>Hệ thống demo</strong> — không cần mật khẩu, chỉ cần email đã đăng ký.
    </div>
  </div>
</div>
<script>
const hints = {
  customer: '💡 Đăng nhập với tư cách <strong>Khách hàng</strong> để mua sắm sách.',
  staff:    '🏪 Đăng nhập với tư cách <strong>Nhân viên</strong> để quản lý kho hàng và đơn hàng.',
  manager:  '👔 Đăng nhập với tư cách <strong>Quản lý</strong> để xem báo cáo và điều hành hệ thống.',
};
const btnColors = { customer: 'btn-primary', staff: 'btn-teal', manager: 'btn-purple' };
function setRole(el) {
  document.querySelectorAll('.role-tab').forEach(t => t.classList.remove('active'));
  el.classList.add('active');
  const role = el.dataset.role;
  document.getElementById('role-input').value = role;
  document.getElementById('role-hint').innerHTML = hints[role];
  const btn = document.getElementById('login-btn');
  btn.className = 'btn ' + btnColors[role];
  btn.style.width = '100%'; btn.style.padding = '.75rem'; btn.style.fontSize = '1rem'; btn.style.marginTop = '.5rem';
}
</script>
{% endblock %}
""")

# ─── staff_dashboard.html ─────────────────────────────────────────────────────
w("staff_dashboard.html", """{% extends "base.html" %}
{% block title %}Staff Dashboard — BookStore{% endblock %}
{% block content %}
<div class="ph">
  <div>
    <h1>📊 Tổng quan nhân viên</h1>
    <p>Xin chào, <strong>{{ request.session.staff_name }}</strong> — {{ request.session.staff_role|upper }}</p>
  </div>
</div>

<div class="stats">
  <div class="stat-card">
    <div class="stat-label">📚 Tổng sách</div>
    <div class="stat-value teal">{{ total_books }}</div>
  </div>
  <div class="stat-card">
    <div class="stat-label">⚠️ Tồn kho thấp</div>
    <div class="stat-value" style="color:var(--warning)">{{ low_stock_count }}</div>
  </div>
  <div class="stat-card">
    <div class="stat-label">📦 Đơn đang xử lý</div>
    <div class="stat-value" style="color:var(--primary)">{{ pending_orders_count }}</div>
  </div>
  <div class="stat-card">
    <div class="stat-label">🚚 Vận chuyển chờ</div>
    <div class="stat-value" style="color:#7c3aed">{{ pending_shipments_count }}</div>
  </div>
</div>

<div style="display:grid;grid-template-columns:1fr 1fr;gap:1.5rem">
  {% if low_stock %}
  <div class="card">
    <div class="card-title">⚠️ Sách tồn kho thấp</div>
    <table>
      <thead><tr><th>Sách</th><th>Tác giả</th><th>Tồn kho</th><th></th></tr></thead>
      <tbody>
        {% for b in low_stock %}
        <tr>
          <td><strong>{{ b.title }}</strong></td>
          <td style="color:var(--muted)">{{ b.author }}</td>
          <td>
            {% if b.stock == 0 %}
              <span class="stock-badge stock-out">Hết hàng</span>
            {% else %}
              <span class="stock-badge stock-low">{{ b.stock }} còn</span>
            {% endif %}
          </td>
          <td><a href="/staff-portal/books/" class="btn btn-teal btn-sm">Cập nhật</a></td>
        </tr>
        {% endfor %}
      </tbody>
    </table>
  </div>
  {% endif %}

  <div class="card">
    <div class="card-title">📦 Đơn hàng gần đây</div>
    {% if recent_orders %}
    <table>
      <thead><tr><th>#</th><th>Khách</th><th>Tổng tiền</th><th>Trạng thái</th></tr></thead>
      <tbody>
        {% for o in recent_orders %}
        <tr>
          <td>#{{ o.id }}</td>
          <td>KH #{{ o.customer_id }}</td>
          <td>{{ o.total_price }} ₫</td>
          <td><span class="tag s-{{ o.status|default:'pending' }}">{{ o.status|default:"pending"|upper }}</span></td>
        </tr>
        {% endfor %}
      </tbody>
    </table>
    <div style="margin-top:1rem">
      <a href="/staff-portal/orders/" class="btn btn-teal btn-sm">Xem tất cả →</a>
    </div>
    {% else %}
    <div class="empty"><div class="ico">📭</div><p>Không có đơn hàng nào</p></div>
    {% endif %}
  </div>
</div>

<div style="display:flex;gap:1rem;margin-top:.5rem;flex-wrap:wrap">
  <a href="/staff-portal/books/" class="btn btn-teal btn-lg">📚 Quản lý kho sách</a>
  <a href="/staff-portal/orders/" class="btn btn-outline btn-lg">📦 Xử lý đơn hàng</a>
  <a href="/staff-portal/shipments/" class="btn btn-secondary btn-lg">🚚 Vận chuyển</a>
</div>
{% endblock %}
""")

# ─── staff_books.html ─────────────────────────────────────────────────────────
w("staff_books.html", """{% extends "base.html" %}
{% block title %}Kho sách — Staff Portal{% endblock %}
{% block content %}
<div class="ph">
  <div>
    <h1>📚 Quản lý kho sách</h1>
    <p>Cập nhật số lượng tồn kho cho từng đầu sách</p>
  </div>
  <a href="/staff-dashboard/" class="btn btn-secondary">← Tổng quan</a>
</div>

{% if error %}<div class="alert alert-error">⚠️ {{ error }}</div>{% endif %}
{% if success %}<div class="alert alert-success">✅ {{ success }}</div>{% endif %}

<div class="card">
  <div class="tw">
    <table>
      <thead>
        <tr>
          <th>#</th><th>Tên sách</th><th>Tác giả</th><th>Giá</th>
          <th>Tồn kho</th><th>Trạng thái</th><th>Cập nhật tồn kho</th>
        </tr>
      </thead>
      <tbody>
        {% for b in books %}
        <tr>
          <td>{{ b.id }}</td>
          <td><strong>{{ b.title }}</strong></td>
          <td style="color:var(--muted)">{{ b.author }}</td>
          <td>{{ b.price }} ₫</td>
          <td><strong>{{ b.stock }}</strong></td>
          <td>
            {% if b.stock == 0 %}
              <span class="stock-badge stock-out">Hết hàng</span>
            {% elif b.stock <= 5 %}
              <span class="stock-badge stock-low">Thấp</span>
            {% else %}
              <span class="stock-badge stock-ok">Đủ hàng</span>
            {% endif %}
          </td>
          <td>
            <form method="post" style="display:flex;gap:.5rem;align-items:center">
              {% csrf_token %}
              <input type="hidden" name="book_id" value="{{ b.id }}">
              <input type="number" name="stock" value="{{ b.stock }}"
                min="0" style="width:80px;padding:.4rem .6rem">
              <button type="submit" class="btn btn-teal btn-sm">Lưu</button>
            </form>
          </td>
        </tr>
        {% empty %}
        <tr><td colspan="7" class="empty">Không có sách nào</td></tr>
        {% endfor %}
      </tbody>
    </table>
  </div>
</div>
{% endblock %}
""")

# ─── staff_orders.html ────────────────────────────────────────────────────────
w("staff_orders.html", """{% extends "base.html" %}
{% block title %}Đơn hàng — Staff Portal{% endblock %}
{% block content %}
<div class="ph">
  <div>
    <h1>📦 Quản lý đơn hàng</h1>
    <p>Xem và cập nhật trạng thái đơn hàng</p>
  </div>
  <a href="/staff-dashboard/" class="btn btn-secondary">← Tổng quan</a>
</div>

{% if error %}<div class="alert alert-error">⚠️ {{ error }}</div>{% endif %}
{% if success %}<div class="alert alert-success">✅ {{ success }}</div>{% endif %}

<div class="card">
  <div class="tw">
    <table>
      <thead>
        <tr>
          <th>#</th><th>Khách hàng</th><th>Tổng tiền</th>
          <th>Địa chỉ</th><th>Trạng thái hiện tại</th><th>Cập nhật trạng thái</th>
        </tr>
      </thead>
      <tbody>
        {% for o in orders %}
        <tr>
          <td>#{{ o.id }}</td>
          <td>KH #{{ o.customer_id }}</td>
          <td><strong>{{ o.total_price }} ₫</strong></td>
          <td style="max-width:180px;font-size:.82rem;color:var(--muted)">{{ o.shipping_address|truncatechars:40 }}</td>
          <td>
            <span class="tag s-{{ o.status|default:'pending' }}">
              {{ o.status|default:"pending"|upper }}
            </span>
          </td>
          <td>
            <form method="post" style="display:flex;gap:.5rem;align-items:center">
              {% csrf_token %}
              <input type="hidden" name="order_id" value="{{ o.id }}">
              <select name="status" style="width:140px;padding:.4rem .5rem">
                <option value="pending" {% if o.status == 'pending' %}selected{% endif %}>Chờ xử lý</option>
                <option value="processing" {% if o.status == 'processing' %}selected{% endif %}>Đang xử lý</option>
                <option value="shipped" {% if o.status == 'shipped' %}selected{% endif %}>Đang giao</option>
                <option value="delivered" {% if o.status == 'delivered' %}selected{% endif %}>Đã giao</option>
                <option value="cancelled" {% if o.status == 'cancelled' %}selected{% endif %}>Đã hủy</option>
              </select>
              <button type="submit" class="btn btn-teal btn-sm">Lưu</button>
            </form>
          </td>
        </tr>
        {% empty %}
        <tr><td colspan="6" class="empty">Không có đơn hàng nào</td></tr>
        {% endfor %}
      </tbody>
    </table>
  </div>
</div>
{% endblock %}
""")

# ─── staff_shipments.html ─────────────────────────────────────────────────────
w("staff_shipments.html", """{% extends "base.html" %}
{% block title %}Vận chuyển — Staff Portal{% endblock %}
{% block content %}
<div class="ph">
  <div>
    <h1>🚚 Quản lý vận chuyển</h1>
    <p>Cập nhật trạng thái và mã vận đơn</p>
  </div>
  <a href="/staff-dashboard/" class="btn btn-secondary">← Tổng quan</a>
</div>

{% if error %}<div class="alert alert-error">⚠️ {{ error }}</div>{% endif %}
{% if success %}<div class="alert alert-success">✅ {{ success }}</div>{% endif %}

<div class="card">
  <div class="tw">
    <table>
      <thead>
        <tr>
          <th>#</th><th>Đơn hàng</th><th>Mã vận đơn</th>
          <th>Trạng thái</th><th>Cập nhật</th>
        </tr>
      </thead>
      <tbody>
        {% for s in shipments %}
        <tr>
          <td>{{ s.id }}</td>
          <td>#{{ s.order_id }}</td>
          <td>
            {% if s.tracking_number %}
              <code style="background:#f1f5f9;padding:.2rem .5rem;border-radius:4px">{{ s.tracking_number }}</code>
            {% else %}
              <span style="color:var(--muted)">—</span>
            {% endif %}
          </td>
          <td>
            <span class="tag s-{{ s.status|default:'pending' }}">{{ s.status|default:"pending"|upper }}</span>
          </td>
          <td>
            <form method="post" style="display:flex;gap:.5rem;align-items:center;flex-wrap:wrap">
              {% csrf_token %}
              <input type="hidden" name="shipment_id" value="{{ s.id }}">
              <input type="text" name="tracking_number" placeholder="Mã vận đơn..."
                value="{{ s.tracking_number|default:'' }}" style="width:130px;padding:.4rem .6rem">
              <select name="status" style="width:130px;padding:.4rem .5rem">
                <option value="pending" {% if s.status == 'pending' %}selected{% endif %}>Chờ lấy hàng</option>
                <option value="processing" {% if s.status == 'processing' %}selected{% endif %}>Đang đóng gói</option>
                <option value="shipped" {% if s.status == 'shipped' %}selected{% endif %}>Đang giao</option>
                <option value="delivered" {% if s.status == 'delivered' %}selected{% endif %}>Đã giao</option>
                <option value="cancelled" {% if s.status == 'cancelled' %}selected{% endif %}>Đã hủy</option>
              </select>
              <button type="submit" class="btn btn-teal btn-sm">Lưu</button>
            </form>
          </td>
        </tr>
        {% empty %}
        <tr><td colspan="5" class="empty">Không có dữ liệu vận chuyển</td></tr>
        {% endfor %}
      </tbody>
    </table>
  </div>
</div>
{% endblock %}
""")

# ─── manager_dashboard.html ───────────────────────────────────────────────────
w("manager_dashboard.html", """{% extends "base.html" %}
{% block title %}Manager Dashboard — BookStore{% endblock %}
{% block content %}
<div class="ph">
  <div>
    <h1>👔 Manager Dashboard</h1>
    <p>Xin chào, <strong>{{ request.session.manager_name }}</strong> — {{ request.session.manager_dept|upper }}</p>
  </div>
</div>

<div class="stats">
  <div class="stat-card">
    <div class="stat-label">💰 Doanh thu</div>
    <div class="stat-value green">{{ total_revenue|floatformat:0 }} ₫</div>
  </div>
  <div class="stat-card">
    <div class="stat-label">📋 Tổng đơn hàng</div>
    <div class="stat-value purple">{{ total_orders }}</div>
  </div>
  <div class="stat-card">
    <div class="stat-label">👤 Khách hàng</div>
    <div class="stat-value" style="color:var(--accent)">{{ total_customers }}</div>
  </div>
  <div class="stat-card">
    <div class="stat-label">📚 Đầu sách</div>
    <div class="stat-value teal">{{ total_books }}</div>
  </div>
  <div class="stat-card">
    <div class="stat-label">🏪 Nhân viên</div>
    <div class="stat-value" style="color:#7c3aed">{{ total_staff }}</div>
  </div>
</div>

{% if status_counts %}
<div class="card" style="margin-bottom:1.5rem">
  <div class="card-title">📊 Phân bổ trạng thái đơn hàng</div>
  <div style="display:flex;gap:1rem;flex-wrap:wrap">
    {% for status, count in status_counts.items %}
    <div style="display:flex;align-items:center;gap:.5rem">
      <span class="tag s-{{ status }}">{{ status|upper }}</span>
      <strong>{{ count }}</strong>
    </div>
    {% endfor %}
  </div>
</div>
{% endif %}

<div class="card">
  <div class="card-title">📋 Đơn hàng gần đây</div>
  {% if recent_orders %}
  <div class="tw">
    <table>
      <thead><tr><th>#</th><th>Khách hàng</th><th>Tổng tiền</th><th>Địa chỉ</th><th>Trạng thái</th></tr></thead>
      <tbody>
        {% for o in recent_orders %}
        <tr>
          <td>#{{ o.id }}</td>
          <td>KH #{{ o.customer_id }}</td>
          <td><strong>{{ o.total_price }} ₫</strong></td>
          <td style="font-size:.82rem;color:var(--muted)">{{ o.shipping_address|truncatechars:40 }}</td>
          <td><span class="tag s-{{ o.status|default:'pending' }}">{{ o.status|default:"pending"|upper }}</span></td>
        </tr>
        {% endfor %}
      </tbody>
    </table>
  </div>
  {% else %}
  <div class="empty"><div class="ico">📭</div><p>Không có đơn hàng nào</p></div>
  {% endif %}
</div>

<div style="display:flex;gap:1rem;flex-wrap:wrap">
  <a href="/manager-portal/books/" class="btn btn-purple btn-lg">📚 Quản lý sách</a>
  <a href="/manager-portal/staff/" class="btn btn-purple btn-lg">👥 Quản lý nhân viên</a>
  <a href="/manager-portal/orders/" class="btn btn-outline btn-lg">📋 Tất cả đơn hàng</a>
  <a href="/manager-portal/catalog/" class="btn btn-secondary btn-lg">🏷️ Danh mục</a>
</div>
{% endblock %}
""")

# ─── manager_books.html ───────────────────────────────────────────────────────
w("manager_books.html", """{% extends "base.html" %}
{% block title %}Quản lý sách — Manager Portal{% endblock %}
{% block content %}
<div class="ph">
  <div>
    <h1>📚 Quản lý sách</h1>
    <p>Thêm, xem và xoá đầu sách trong hệ thống</p>
  </div>
  <a href="/manager-dashboard/" class="btn btn-secondary">← Dashboard</a>
</div>

{% if error %}<div class="alert alert-error">⚠️ {{ error }}</div>{% endif %}

<div class="card">
  <div class="card-title">➕ Thêm sách mới</div>
  <form method="post">
    {% csrf_token %}
    <input type="hidden" name="action" value="add">
    <div class="fgrid">
      <div class="fg">
        <label>Tên sách</label>
        <input type="text" name="title" required placeholder="Nhập tên sách...">
      </div>
      <div class="fg">
        <label>Tác giả</label>
        <input type="text" name="author" required placeholder="Tên tác giả...">
      </div>
      <div class="fg">
        <label>Giá (₫)</label>
        <input type="number" name="price" required min="0" step="0.01" placeholder="99000">
      </div>
      <div class="fg">
        <label>Tồn kho</label>
        <input type="number" name="stock" required min="0" value="10">
      </div>
    </div>
    <button type="submit" class="btn btn-purple">➕ Thêm sách</button>
  </form>
</div>

<div class="card">
  <div class="card-title">📋 Danh sách sách ({{ books|length }})</div>
  <div class="tw">
    <table>
      <thead><tr><th>#</th><th>Tên sách</th><th>Tác giả</th><th>Giá</th><th>Tồn kho</th><th></th></tr></thead>
      <tbody>
        {% for b in books %}
        <tr>
          <td>{{ b.id }}</td>
          <td><strong>{{ b.title }}</strong></td>
          <td style="color:var(--muted)">{{ b.author }}</td>
          <td>{{ b.price }} ₫</td>
          <td>
            {% if b.stock == 0 %}
              <span class="stock-badge stock-out">Hết</span>
            {% elif b.stock <= 5 %}
              <span class="stock-badge stock-low">{{ b.stock }}</span>
            {% else %}
              <span class="stock-badge stock-ok">{{ b.stock }}</span>
            {% endif %}
          </td>
          <td>
            <form method="post" style="display:inline">
              {% csrf_token %}
              <input type="hidden" name="action" value="delete">
              <input type="hidden" name="book_id" value="{{ b.id }}">
              <button type="submit" class="btn btn-danger btn-sm"
                onclick="return confirm('Xaó sách này?')">Xoá</button>
            </form>
          </td>
        </tr>
        {% empty %}
        <tr><td colspan="6" class="empty">Không có sách nào</td></tr>
        {% endfor %}
      </tbody>
    </table>
  </div>
</div>
{% endblock %}
""")

# ─── manager_staff.html ───────────────────────────────────────────────────────
w("manager_staff.html", """{% extends "base.html" %}
{% block title %}Quản lý nhân viên — Manager Portal{% endblock %}
{% block content %}
<div class="ph">
  <div>
    <h1>👥 Quản lý nhân viên</h1>
    <p>Thêm, xem và xoá nhân viên trong hệ thống</p>
  </div>
  <a href="/manager-dashboard/" class="btn btn-secondary">← Dashboard</a>
</div>

{% if error %}<div class="alert alert-error">⚠️ {{ error }}</div>{% endif %}

<div class="card">
  <div class="card-title">➕ Thêm nhân viên mới</div>
  <form method="post">
    {% csrf_token %}
    <input type="hidden" name="action" value="add">
    <div class="fgrid">
      <div class="fg">
        <label>Họ tên</label>
        <input type="text" name="name" required placeholder="Nguyễn Văn A">
      </div>
      <div class="fg">
        <label>Email</label>
        <input type="email" name="email" required placeholder="nhanvien@bookstore.com">
      </div>
      <div class="fg">
        <label>Vai trò</label>
        <select name="role">
          <option value="staff">Staff</option>
          <option value="librarian">Librarian</option>
          <option value="admin">Admin</option>
        </select>
      </div>
      <div class="fg">
        <label>Số điện thoại</label>
        <input type="text" name="phone" placeholder="0912345678">
      </div>
    </div>
    <button type="submit" class="btn btn-purple">➕ Thêm nhân viên</button>
  </form>
</div>

<div class="card">
  <div class="card-title">👥 Danh sách nhân viên ({{ staff_members|length }})</div>
  <div class="tw">
    <table>
      <thead><tr><th>#</th><th>Tên</th><th>Email</th><th>Vai trò</th><th>SĐT</th><th></th></tr></thead>
      <tbody>
        {% for s in staff_members %}
        <tr>
          <td>{{ s.id }}</td>
          <td><strong>{{ s.name }}</strong></td>
          <td style="color:var(--muted)">{{ s.email }}</td>
          <td>
            {% if s.role == 'admin' %}
              <span class="tag tag-red">ADMIN</span>
            {% elif s.role == 'librarian' %}
              <span class="tag tag-blue">LIBRARIAN</span>
            {% else %}
              <span class="tag tag-teal">STAFF</span>
            {% endif %}
          </td>
          <td style="color:var(--muted)">{{ s.phone|default:"—" }}</td>
          <td>
            <form method="post" style="display:inline">
              {% csrf_token %}
              <input type="hidden" name="action" value="delete">
              <input type="hidden" name="staff_id" value="{{ s.id }}">
              <button type="submit" class="btn btn-danger btn-sm"
                onclick="return confirm('Xoá nhân viên này?')">Xoá</button>
            </form>
          </td>
        </tr>
        {% empty %}
        <tr><td colspan="6" class="empty">Không có nhân viên nào</td></tr>
        {% endfor %}
      </tbody>
    </table>
  </div>
</div>
{% endblock %}
""")

# ─── manager_orders.html ──────────────────────────────────────────────────────
w("manager_orders.html", """{% extends "base.html" %}
{% block title %}Tất cả đơn hàng — Manager Portal{% endblock %}
{% block content %}
<div class="ph">
  <div>
    <h1>📋 Tất cả đơn hàng</h1>
    <p>Tổng hợp đơn hàng, thanh toán và vận chuyển</p>
  </div>
  <a href="/manager-dashboard/" class="btn btn-secondary">← Dashboard</a>
</div>

<div class="card">
  <div class="tw">
    <table>
      <thead>
        <tr>
          <th>#</th><th>Khách</th><th>Tổng tiền</th>
          <th>Địa chỉ</th><th>Trạng thái</th>
          <th>Thanh toán</th><th>Vận chuyển</th>
        </tr>
      </thead>
      <tbody>
        {% for o in orders %}
        <tr>
          <td>#{{ o.id }}</td>
          <td>KH #{{ o.customer_id }}</td>
          <td><strong>{{ o.total_price }} ₫</strong></td>
          <td style="font-size:.82rem;color:var(--muted);max-width:160px">
            {{ o.shipping_address|truncatechars:35 }}
          </td>
          <td><span class="tag s-{{ o.status|default:'pending' }}">{{ o.status|default:"pending"|upper }}</span></td>
          <td>
            {% if o.payment %}
              <span class="tag tag-green">{{ o.payment.method|default:"—"|upper }}</span>
            {% else %}
              <span style="color:var(--muted);font-size:.82rem">Chưa TT</span>
            {% endif %}
          </td>
          <td>
            {% if o.shipment %}
              <span class="tag s-{{ o.shipment.status|default:'pending' }}">{{ o.shipment.status|default:"pending"|upper }}</span>
              {% if o.shipment.tracking_number %}
                <br><code style="font-size:.75rem;color:var(--muted)">{{ o.shipment.tracking_number }}</code>
              {% endif %}
            {% else %}
              <span style="color:var(--muted);font-size:.82rem">Chưa có</span>
            {% endif %}
          </td>
        </tr>
        {% empty %}
        <tr><td colspan="7" class="empty">Không có đơn hàng nào</td></tr>
        {% endfor %}
      </tbody>
    </table>
  </div>
</div>
{% endblock %}
""")

# ─── manager_catalog.html ─────────────────────────────────────────────────────
w("manager_catalog.html", """{% extends "base.html" %}
{% block title %}Danh mục — Manager Portal{% endblock %}
{% block content %}
<div class="ph">
  <div>
    <h1>🏷️ Quản lý danh mục</h1>
    <p>Thêm và xoá danh mục sách</p>
  </div>
  <a href="/manager-dashboard/" class="btn btn-secondary">← Dashboard</a>
</div>

{% if error %}<div class="alert alert-error">⚠️ {{ error }}</div>{% endif %}

<div style="display:grid;grid-template-columns:1fr 1fr;gap:1.5rem;align-items:start">
  <div class="card">
    <div class="card-title">➕ Thêm danh mục mới</div>
    <form method="post">
      {% csrf_token %}
      <input type="hidden" name="action" value="add">
      <div class="fg">
        <label>Tên danh mục</label>
        <input type="text" name="name" required placeholder="Ví dụ: Văn học, Khoa học...">
      </div>
      <div class="fg">
        <label>Mô tả</label>
        <textarea name="description" rows="3" placeholder="Mô tả ngắn..."></textarea>
      </div>
      <button type="submit" class="btn btn-purple">➕ Thêm danh mục</button>
    </form>
  </div>

  <div class="card">
    <div class="card-title">🏷️ Danh sách danh mục ({{ categories|length }})</div>
    {% for c in categories %}
    <div style="display:flex;justify-content:space-between;align-items:center;
      padding:.75rem;border-bottom:1px solid var(--border)">
      <div>
        <strong>{{ c.name }}</strong>
        {% if c.description %}
        <div style="font-size:.82rem;color:var(--muted);margin-top:.2rem">{{ c.description }}</div>
        {% endif %}
      </div>
      <form method="post" style="display:inline">
        {% csrf_token %}
        <input type="hidden" name="action" value="delete">
        <input type="hidden" name="category_id" value="{{ c.id }}">
        <button type="submit" class="btn btn-danger btn-sm"
          onclick="return confirm('Xoá danh mục này?')">Xoá</button>
      </form>
    </div>
    {% empty %}
    <div class="empty"><div class="ico">🏷️</div><p>Không có danh mục nào</p></div>
    {% endfor %}
  </div>
</div>
{% endblock %}
""")

print("\nAll role-based templates written successfully!")
