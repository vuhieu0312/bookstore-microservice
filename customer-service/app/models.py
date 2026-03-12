from django.db import models


class Job(models.TextChoices):
    # ── Công nghệ & Kỹ thuật ────────────────────────────────────────
    SOFTWARE_ENGINEER   = 'software_engineer',   'Kỹ sư phần mềm'
    DATA_SCIENTIST      = 'data_scientist',       'Khoa học dữ liệu'
    IT_ADMINISTRATOR    = 'it_administrator',     'Quản trị hệ thống'
    NETWORK_ENGINEER    = 'network_engineer',     'Kỹ sư mạng'
    CYBERSECURITY       = 'cybersecurity',        'An ninh mạng'
    AI_ML_ENGINEER      = 'ai_ml_engineer',       'Kỹ sư AI/ML'
    # ── Giáo dục & Nghiên cứu ─────────────────────────────────────
    TEACHER             = 'teacher',              'Giáo viên / Giảng viên'
    RESEARCHER          = 'researcher',           'Nghiên cứu viên'
    STUDENT             = 'student',              'Học sinh / Sinh viên'
    LIBRARIAN           = 'librarian',            'Thư viện viên'
    # ── Y tế & Sức khoẻ ────────────────────────────────────────────
    DOCTOR              = 'doctor',               'Bác sĩ'
    NURSE               = 'nurse',                'Y tá'
    PHARMACIST          = 'pharmacist',           'Dược sĩ'
    # ── Kinh doanh & Tài chính ─────────────────────────────────────
    ACCOUNTANT          = 'accountant',           'Kế toán'
    FINANCIAL_ANALYST   = 'financial_analyst',    'Phân tích tài chính'
    BUSINESS_ANALYST    = 'business_analyst',     'Phân tích kinh doanh'
    ENTREPRENEUR        = 'entrepreneur',         'Doanh nhân / Chủ doanh nghiệp'
    MARKETING_SPECIALIST= 'marketing_specialist', 'Chuyên viên Marketing'
    SALESPERSON         = 'salesperson',          'Nhân viên kinh doanh'
    HR_SPECIALIST       = 'hr_specialist',        'Chuyên viên nhân sự'
    # ── Sáng tạo & Truyền thông ─────────────────────────────────────
    DESIGNER            = 'designer',             'Nhà thiết kế'
    JOURNALIST          = 'journalist',           'Nhà báo'
    CONTENT_CREATOR     = 'content_creator',      'Content Creator'
    PHOTOGRAPHER        = 'photographer',         'Nhiếp ảnh gia'
    WRITER_AUTHOR       = 'writer_author',        'Nhà văn / Tác giả'
    # ── Nhà nước & Pháp luật ──────────────────────────────────────
    CIVIL_SERVANT       = 'civil_servant',        'Công chức / Viên chức'
    LAWYER              = 'lawyer',               'Luật sư'
    JUDGE               = 'judge',                'Thẩm phán'
    POLICE              = 'police',               'Cảnh sát / Quân đội'
    # ── Dịch vụ & Khác ─────────────────────────────────────────────
    ENGINEER_CIVIL      = 'engineer_civil',       'Kỹ sư xây dựng'
    ARCHITECT           = 'architect',            'Kiến trúc sư'
    CHEF                = 'chef',                 'Bếp trưởng / Đầu bếp'
    FREELANCER          = 'freelancer',           'Freelancer'
    RETIRED             = 'retired',              'Hưu trí'
    HOMEMAKER           = 'homemaker',            'Nội trợ'
    OTHER               = 'other',                'Khác'


class Address(models.Model):
    """Một khách hàng có thể có nhiều địa chỉ (nhà, cơ quan, ...)."""
    TYPE_CHOICES = [
        ('home',    'Nhà riêng'),
        ('work',    'Cơ quan'),
        ('other',   'Khác'),
    ]
    customer     = models.ForeignKey(
                       'Customer',
                       on_delete=models.CASCADE,
                       related_name='addresses',
                   )
    address_type = models.CharField(max_length=10, choices=TYPE_CHOICES, default='home')
    street       = models.CharField(max_length=255)
    ward         = models.CharField(max_length=100, blank=True)   # Phường/Xã
    district     = models.CharField(max_length=100, blank=True)   # Quận/Huyện
    city         = models.CharField(max_length=100, default='Hà Nội')
    country      = models.CharField(max_length=100, default='Việt Nam')
    postal_code  = models.CharField(max_length=20, blank=True)
    is_default   = models.BooleanField(default=False)

    class Meta:
        ordering = ['-is_default', 'id']

    def save(self, *args, **kwargs):
        # Đảm bảo chỉ 1 địa chỉ được đánh dấu is_default=True mỗi khách
        if self.is_default:
            Address.objects.filter(
                customer=self.customer, is_default=True
            ).exclude(pk=self.pk).update(is_default=False)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.street}, {self.district}, {self.city}"


class Customer(models.Model):
    name       = models.CharField(max_length=255)
    email      = models.EmailField(unique=True)
    phone      = models.CharField(max_length=20, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    gender     = models.CharField(
                     max_length=10,
                     choices=[('male', 'Nam'), ('female', 'Nữ'), ('other', 'Khác')],
                     blank=True,
                 )
    job        = models.CharField(
                     max_length=50,
                     choices=Job.choices,
                     default=Job.OTHER,
                     blank=True,
                 )
    avatar_url = models.URLField(blank=True)
    is_active  = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def updateCustomer(self, **kwargs):
        """Cập nhật thông tin cá nhân khách hàng."""
        allowed = {'name', 'phone', 'date_of_birth', 'gender', 'job', 'avatar_url', 'is_active'}
        for field, value in kwargs.items():
            if field in allowed:
                setattr(self, field, value)
        self.save()
        return self

    def updateCart(self, cart_service_url, action, book_id, quantity=1):
        """
        Thao tác giỏ hàng qua cart-service.
        action: 'add' | 'remove' | 'clear'
        """
        import requests as req
        if action == 'clear':
            resp = req.delete(
                f"{cart_service_url}/carts/{self.id}/clear/",
                timeout=5,
            )
            return resp.status_code

        # Lấy hoặc tạo giỏ hàng
        all_carts = req.get(f"{cart_service_url}/carts/", timeout=5).json()
        cart = next((c for c in all_carts if c.get('customer_id') == self.id), None)
        if not cart:
            cart = req.post(
                f"{cart_service_url}/carts/",
                json={'customer_id': self.id},
                timeout=5,
            ).json()

        if action == 'add':
            resp = req.post(
                f"{cart_service_url}/cart-items/",
                json={'cart': cart['id'], 'book_id': book_id, 'quantity': quantity},
                timeout=5,
            )
        elif action == 'remove':
            items = req.get(f"{cart_service_url}/carts/{self.id}/", timeout=5).json()
            item = next((i for i in items if i.get('book_id') == book_id), None)
            if item:
                resp = req.delete(
                    f"{cart_service_url}/cart-items/{item['id']}/",
                    timeout=5,
                )
            else:
                return 404
        else:
            raise ValueError(f"action không hợp lệ: {action}")

        return resp.status_code

    def __str__(self):
        return f"{self.name} <{self.email}>"
