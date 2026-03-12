from django.db import models


class Category(models.TextChoices):
    # ── Khoa học tự nhiên ────────────────────────────────────
    MATHEMATICS     = 'mathematics',      'Toán học'
    PHYSICS         = 'physics',          'Vật lý'
    CHEMISTRY       = 'chemistry',        'Hóa học'
    BIOLOGY         = 'biology',          'Sinh học'
    ASTRONOMY       = 'astronomy',        'Thiên văn học'
    EARTH_SCIENCE   = 'earth_science',    'Khoa học Trái Đất'
    # ── Khoa học xã hội & nhân văn ──────────────────────────
    HISTORY         = 'history',          'Lịch sử'
    GEOGRAPHY       = 'geography',        'Địa lý'
    POLITICS        = 'politics',         'Chính trị - Xã hội'
    LAW             = 'law',              'Pháp luật'
    ECONOMICS       = 'economics',        'Kinh tế học'
    PHILOSOPHY      = 'philosophy',       'Triết học'
    PSYCHOLOGY      = 'psychology',       'Tâm lý học'
    SOCIOLOGY       = 'sociology',        'Xã hội học'
    EDUCATION       = 'education',        'Giáo dục - Sư phạm'
    RELIGION        = 'religion',         'Tôn giáo - Tâm linh'
    LANGUAGE        = 'language',         'Ngôn ngữ học'
    # ── Công nghệ & kỹ thuật ────────────────────────────────
    COMPUTER_SCIENCE = 'computer_science','Khoa học máy tính'
    ENGINEERING     = 'engineering',      'Kỹ thuật - Công nghệ'
    MEDICINE        = 'medicine',         'Y học - Sức khoẻ'
    ARCHITECTURE    = 'architecture',     'Kiến trúc - Xây dựng'
    AGRICULTURE     = 'agriculture',      'Nông nghiệp'
    ENVIRONMENT     = 'environment',      'Môi trường - Sinh thái'
    # ── Kinh doanh & phát triển bản thân ────────────────────
    BUSINESS        = 'business',         'Kinh doanh - Quản trị'
    FINANCE         = 'finance',          'Tài chính - Đầu tư'
    MARKETING       = 'marketing',        'Marketing - Bán hàng'
    SELF_HELP       = 'self_help',        'Phát triển bản thân'
    LEADERSHIP      = 'leadership',       'Lãnh đạo - Kỹ năng mềm'
    # ── Văn học & nghệ thuật ────────────────────────────────
    LITERATURE      = 'literature',       'Văn học'
    POETRY          = 'poetry',           'Thơ ca'
    BIOGRAPHY       = 'biography',        'Tiểu sử - Hồi ký'
    ART             = 'art',              'Nghệ thuật - Hội hoạ'
    MUSIC           = 'music',            'Âm nhạc'
    PHOTOGRAPHY     = 'photography',      'Nhiếp ảnh'
    COMICS          = 'comics',           'Truyện tranh - Manga'
    # ── Thể loại hư cấu ─────────────────────────────────────
    SCIENCE_FICTION = 'science_fiction',  'Khoa học viễn tưởng'
    FANTASY         = 'fantasy',          'Giả tưởng - Kỳ ảo'
    MYSTERY         = 'mystery',          'Trinh thám - Điều tra'
    THRILLER        = 'thriller',         'Kinh dị - Hồi hộp'
    HORROR          = 'horror',           'Kinh dị'
    ROMANCE         = 'romance',          'Lãng mạn'
    ADVENTURE       = 'adventure',        'Phiêu lưu - Mạo hiểm'
    HISTORICAL_FICTION = 'historical_fiction', 'Tiểu thuyết lịch sử'
    # ── Thiếu nhi & giáo dục ────────────────────────────────
    CHILDREN        = 'children',         'Thiếu nhi'
    YOUNG_ADULT     = 'young_adult',      'Thanh thiếu niên'
    TEXTBOOK        = 'textbook',         'Sách giáo khoa'
    REFERENCE       = 'reference',        'Sách tham khảo'
    # ── Phong cách sống ─────────────────────────────────────
    COOKING         = 'cooking',          'Ẩm thực - Nấu ăn'
    TRAVEL          = 'travel',           'Du lịch - Khám phá'
    SPORTS          = 'sports',           'Thể thao - Sức khoẻ'
    PARENTING       = 'parenting',        'Nuôi dạy con'
    HOME_GARDEN     = 'home_garden',      'Nhà cửa - Vườn tược'
    FASHION         = 'fashion',          'Thời trang - Làm đẹp'
    # ── Khác ────────────────────────────────────────────────
    DICTIONARY      = 'dictionary',       'Từ điển'
    ENCYCLOPEDIA    = 'encyclopedia',     'Bách khoa toàn thư'
    OTHER           = 'other',            'Khác'


class Publisher(models.Model):
    name         = models.CharField(max_length=255)
    address      = models.TextField(blank=True)
    email        = models.EmailField(blank=True)
    phone        = models.CharField(max_length=20, blank=True)
    website      = models.URLField(blank=True)
    founded_year = models.IntegerField(null=True, blank=True)
    country      = models.CharField(max_length=100, blank=True, default='Vietnam')

    def __str__(self):
        return self.name


class Book(models.Model):
    title          = models.CharField(max_length=255)
    author         = models.CharField(max_length=255)
    price          = models.DecimalField(max_digits=10, decimal_places=2)
    stock          = models.IntegerField(default=0)
    category       = models.CharField(
                         max_length=50,
                         choices=Category.choices,
                         default=Category.OTHER,
                     )
    publisher      = models.ForeignKey(
                         Publisher,
                         on_delete=models.SET_NULL,
                         null=True, blank=True,
                         related_name='books',
                     )
    description    = models.TextField(blank=True)
    isbn           = models.CharField(max_length=20, blank=True, null=True, unique=True)
    published_year = models.IntegerField(null=True, blank=True)
    language       = models.CharField(max_length=50, default='Vietnamese')
    pages          = models.IntegerField(null=True, blank=True)
    cover_image    = models.URLField(blank=True)
    created_at     = models.DateTimeField(auto_now_add=True)
    updated_at     = models.DateTimeField(auto_now=True)

    def updateBook(self, **kwargs):
        """Cập nhật nhiều trường của sách và lưu vào DB."""
        allowed = {
            'title', 'author', 'price', 'stock', 'category',
            'publisher', 'description', 'isbn', 'published_year',
            'language', 'pages', 'cover_image',
        }
        for field, value in kwargs.items():
            if field in allowed:
                setattr(self, field, value)
        self.save()
        return self

    def updatePrice(self, new_price):
        """Cập nhật chỉ giá sách."""
        self.price = new_price
        self.save(update_fields=['price', 'updated_at'])
        return self

    def __str__(self):
        return self.title
