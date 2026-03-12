# -*- coding: utf-8 -*-
import os

TDIR = r"c:\bookstore-microservice\api-gateway\templates"

def w(name, content):
    path = os.path.join(TDIR, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  OK: {name}")

# ─────────────────────────────────────────────────────────────
# BASE.HTML
# ─────────────────────────────────────────────────────────────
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
  --shadow:0 1px 3px rgba(0,0,0,.08);
  --shadow-md:0 4px 6px -1px rgba(0,0,0,.1);
  --r:12px
}
body{font-family:"Inter",sans-serif;background:var(--bg);color:var(--text);min-height:100vh}
/* NAV */
nav{background:linear-gradient(135deg,var(--primary),var(--primary-dark));
  padding:0 1.5rem;display:flex;align-items:center;height:64px;
  box-shadow:var(--shadow-md);position:sticky;top:0;z-index:100;gap:.25rem}
.brand{color:#fff;font-size:1.2rem;font-weight:800;text-decoration:none;
  display:flex;align-items:center;gap:.4rem;margin-right:.75rem;white-space:nowrap}
nav a{color:rgba(255,255,255,.85);text-decoration:none;font-size:.875rem;
  font-weight:500;padding:.4rem .75rem;border-radius:8px;
  transition:background .18s,color .18s;white-space:nowrap}
nav a:hover,nav a.active{background:rgba(255,255,255,.18);color:#fff}
.spacer{flex:1}
.sep{width:1px;height:22px;background:rgba(255,255,255,.22);margin:0 .4rem;flex-shrink:0}
.nav-greeting{color:rgba(255,255,255,.95);font-size:.85rem;font-weight:600;
  padding:.35rem .6rem;white-space:nowrap}
.btn-nav-login{background:transparent;color:rgba(255,255,255,.9);
  border:1px solid rgba(255,255,255,.4);padding:.35rem .9rem;border-radius:8px;
  font-size:.85rem;font-weight:500;text-decoration:none;transition:background .18s}
.btn-nav-login:hover{background:rgba(255,255,255,.12)}
.btn-nav-register{background:rgba(255,255,255,.18);color:#fff;
  border:1px solid rgba(255,255,255,.3);padding:.35rem .9rem;border-radius:8px;
  font-size:.85rem;font-weight:600;text-decoration:none;transition:background .18s}
.btn-nav-register:hover{background:rgba(255,255,255,.28)}
.admin-lnk{font-size:.75rem;opacity:.55}
.admin-lnk:hover{opacity:1}
/* LAYOUT */
main{max-width:1200px;margin:0 auto;padding:2rem 1.5rem}
/* PAGE HEADER */
.ph{margin-bottom:1.75rem;display:flex;align-items:center;
  justify-content:space-between;flex-wrap:wrap;gap:1rem}
.ph h1{font-size:1.6rem;font-weight:700;display:flex;align-items:center;gap:.5rem}
.ph p{color:var(--muted);font-size:.9rem;margin-top:.25rem}
/* CARD */
.card{background:var(--card);border:1px solid var(--border);border-radius:var(--r);
  box-shadow:var(--shadow);padding:1.5rem;margin-bottom:1.5rem}
.card-title{font-size:1rem;font-weight:600;margin-bottom:1.2rem;
  display:flex;align-items:center;gap:.5rem}
/* FORM */
.fg{display:flex;flex-direction:column;gap:.35rem}
.fgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:1rem}
label{font-size:.78rem;font-weight:600;color:var(--muted);
  text-transform:uppercase;letter-spacing:.5px}
input,select,textarea{padding:.6rem .85rem;border:1px solid var(--border);
  border-radius:8px;font-size:.9rem;font-family:inherit;outline:none;
  transition:border .2s,box-shadow .2s;background:#fff;width:100%}
textarea{resize:vertical;min-height:80px}
input:focus,select:focus,textarea:focus{
  border-color:var(--primary);box-shadow:0 0 0 3px var(--primary-light)}
/* BUTTONS */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:.4rem;
  padding:.6rem 1.2rem;border:none;border-radius:8px;font-size:.88rem;
  font-weight:600;cursor:pointer;text-decoration:none;
  transition:opacity .2s,transform .1s;font-family:inherit}
.btn:active{transform:scale(.97)}
.btn-primary{background:var(--primary);color:#fff}
.btn-primary:hover{opacity:.88}
.btn-danger{background:var(--danger);color:#fff}
.btn-danger:hover{opacity:.88}
.btn-success{background:var(--success);color:#fff}
.btn-success:hover{opacity:.88}
.btn-sm{padding:.35rem .75rem;font-size:.8rem}
.btn-lg{padding:.75rem 2rem;font-size:1rem}
.btn-outline{background:transparent;border:1.5px solid var(--primary);color:var(--primary)}
.btn-outline:hover{background:var(--primary-light)}
.btn-secondary{background:#f1f5f9;color:var(--text);border:1px solid var(--border)}
.btn-secondary:hover{background:#e2e8f0}
.btn-white{background:#fff;color:var(--primary)}
.btn-white:hover{background:#ede9fe}
/* TABLE */
.tw{overflow-x:auto}
table{width:100%;border-collapse:collapse;font-size:.9rem}
thead tr{background:var(--bg);border-bottom:2px solid var(--border)}
thead th{padding:.75rem 1rem;text-align:left;font-size:.78rem;font-weight:600;
  text-transform:uppercase;letter-spacing:.5px;color:var(--muted)}
tbody tr{border-bottom:1px solid var(--border);transition:background .15s}
tbody tr:last-child{border-bottom:none}
tbody tr:hover{background:#f1f5f9}
td{padding:.8rem 1rem;vertical-align:middle}
/* ALERTS */
.alert{padding:.85rem 1.1rem;border-radius:8px;font-size:.88rem;font-weight:500;
  margin-bottom:1.25rem;display:flex;align-items:center;gap:.6rem}
.alert-error{background:var(--danger-light);color:#b91c1c;border:1px solid #fca5a5}
.alert-success{background:var(--success-light);color:#065f46;border:1px solid #6ee7b7}
.alert-warning{background:var(--warning-light);color:#92400e;border:1px solid #fcd34d}
/* EMPTY */
.empty{text-align:center;padding:3rem 1rem;color:var(--muted)}
.empty .ico{font-size:3rem;margin-bottom:.75rem}
/* TAGS */
.tag{display:inline-block;padding:.2rem .6rem;border-radius:6px;font-size:.78rem;font-weight:600}
.tag-blue{background:var(--primary-light);color:var(--primary-dark)}
.tag-green{background:var(--success-light);color:#065f46}
.tag-red{background:var(--danger-light);color:#b91c1c}
.tag-yellow{background:var(--warning-light);color:#92400e}
/* STATS */
.stats{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:1rem;margin-bottom:1.75rem}
.stat-card{background:var(--card);border:1px solid var(--border);border-radius:var(--r);
  padding:1.25rem 1.5rem;box-shadow:var(--shadow)}
.stat-label{font-size:.75rem;font-weight:600;text-transform:uppercase;
  letter-spacing:.5px;color:var(--muted);margin-bottom:.4rem}
.stat-value{font-size:2rem;font-weight:700;color:var(--primary);line-height:1}
/* BOOK GRID */
.books-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:1.25rem}
.book-card{background:var(--card);border:1px solid var(--border);border-radius:var(--r);
  box-shadow:var(--shadow);overflow:hidden;transition:transform .2s,box-shadow .2s;
  display:flex;flex-direction:column;color:inherit}
.book-card:hover{transform:translateY(-4px);box-shadow:var(--shadow-md)}
.book-cover{background:linear-gradient(135deg,#e0e7ff,#c7d2fe);height:170px;
  display:flex;align-items:center;justify-content:center;font-size:3.5rem;
  position:relative}
.book-info{padding:1rem;flex:1;display:flex;flex-direction:column;gap:.3rem}
.book-title{font-weight:700;font-size:.92rem;line-height:1.3}
.book-author{font-size:.8rem;color:var(--muted)}
.book-price{font-size:1.05rem;font-weight:700;color:var(--primary);
  margin-top:auto;padding-top:.5rem}
/* SEARCH */
.search-bar{display:flex;gap:.75rem;margin-bottom:1.5rem}
.search-bar input{flex:1;padding:.7rem 1rem;border:1.5px solid var(--border);
  border-radius:10px;font-size:.95rem;width:auto}
/* HERO */
.hero{background:linear-gradient(135deg,var(--primary),var(--primary-dark) 55%,#312e81);
  border-radius:var(--r);padding:4rem 2.5rem;text-align:center;color:#fff;
  margin-bottom:2.5rem;position:relative;overflow:hidden}
.hero::before{content:'';position:absolute;top:-60px;right:-60px;width:250px;
  height:250px;background:rgba(255,255,255,.05);border-radius:50%}
.hero h1{font-size:2.4rem;font-weight:800;margin-bottom:1rem;position:relative}
.hero p{font-size:1.05rem;opacity:.9;margin-bottom:2rem;position:relative}
.hero-btns{display:flex;gap:1rem;justify-content:center;flex-wrap:wrap;position:relative}
/* RATING */
.stars{color:#f59e0b}
.rb{display:inline-flex;align-items:center;gap:.3rem;background:var(--warning-light);
  color:#92400e;padding:.2rem .6rem;border-radius:6px;font-size:.82rem;font-weight:600}
/* REVIEW */
.rev-item{border-bottom:1px solid var(--border);padding:1.1rem 0}
.rev-item:last-child{border-bottom:none}
.rev-hd{display:flex;justify-content:space-between;align-items:center;margin-bottom:.4rem}
/* ORDER STATUS */
.s-pending{background:#fef3c7;color:#92400e}
.s-processing{background:#dbeafe;color:#1e40af}
.s-shipped{background:#ede9fe;color:#6d28d9}
.s-delivered{background:#d1fae5;color:#065f46}
.s-cancelled{background:var(--danger-light);color:#b91c1c}
/* CART/CHECKOUT */
.two-col{display:grid;grid-template-columns:1fr 300px;gap:1.5rem;align-items:start}
/* AUTH */
.auth-wrap{min-height:calc(100vh - 64px);display:flex;align-items:center;
  justify-content:center;padding:2rem 1rem}
.auth-card{background:var(--card);border:1px solid var(--border);
  border-radius:var(--r);box-shadow:var(--shadow-md);padding:2.5rem;
  width:100%;max-width:440px}
.auth-card h1{font-size:1.6rem;font-weight:800;margin-bottom:.4rem}
.auth-card .sub{color:var(--muted);font-size:.9rem;margin-bottom:2rem}
@media(max-width:768px){
  .hero h1{font-size:1.7rem}
  .two-col{grid-template-columns:1fr}
  .books-grid{grid-template-columns:repeat(auto-fill,minmax(150px,1fr))}
}
</style>
</head>
<body>
<nav>
  <a class="brand" href="/">&#128218; BookStore</a>
  <a href="/shop/" {% if request.path == '/shop/' %}class="active"{% endif %}>&#128717;&#65039; Cửa hàng</a>
  <a href="/recommendations/" {% if request.path == '/recommendations/' %}class="active"{% endif %}>&#10024; Gợi ý</a>
  <span class="spacer"></span>
  {% if request.session.customer_id %}
    <span class="nav-greeting">Xin chào, {{ request.session.customer_name }}!</span>
    <a href="/my-cart/" {% if request.path == '/my-cart/' %}class="active"{% endif %}>&#128722; Giỏ hàng</a>
    <a href="/my-orders/" {% if request.path == '/my-orders/' %}class="active"{% endif %}>&#128230; Đơn hàng</a>
    <span class="sep"></span>
    <a href="/logout/" class="btn-nav-login">Đăng xuất</a>
  {% else %}
    <a href="/login/" class="btn-nav-login">Đăng nhập</a>
    <a href="/register/" class="btn-nav-register">Đăng ký</a>
  {% endif %}
  <span class="sep"></span>
  <a href="/books/" class="admin-lnk">&#9881;&#65039; Admin</a>
</nav>
<main>{% block content %}{% endblock %}</main>
</body>
</html>""")

print("base.html done")
