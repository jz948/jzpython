"""数据模型：用户（角色）、资产信息、领用记录。"""
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """系统用户：管理员 / 员工。"""
    ROLE_ADMIN = "admin"
    ROLE_STAFF = "staff"
    ROLE_CHOICES = [
        (ROLE_ADMIN, "管理员"),
        (ROLE_STAFF, "员工"),
    ]
    role = models.CharField("角色", max_length=10, choices=ROLE_CHOICES, default=ROLE_STAFF)
    name = models.CharField("姓名", max_length=50, blank=True)
    phone = models.CharField("手机", max_length=20, blank=True)

    class Meta:
        verbose_name = "用户"
        verbose_name_plural = "用户"

    @property
    def is_admin(self):
        return self.role == self.ROLE_ADMIN

    def __str__(self):
        return f"{self.username}（{self.get_role_display()}）"


class Asset(models.Model):
    """资产信息。按最终需求不展示数量与当前位置。"""
    code = models.CharField("资产编号", max_length=50, unique=True)
    name = models.CharField("设备名称", max_length=100)
    category = models.CharField("资产分类", max_length=50, blank=True)
    remark = models.CharField("备注说明", max_length=200, blank=True)
    created_at = models.DateTimeField("创建时间", auto_now_add=True)

    class Meta:
        verbose_name = "资产信息"
        verbose_name_plural = "资产信息"
        ordering = ["id"]

    def __str__(self):
        return f"{self.code} {self.name}"


class BorrowRecord(models.Model):
    """领用记录：员工申请后上交至管理员的资产领用列表。"""
    STATUS_PENDING = "pending"
    STATUS_APPROVED = "approved"
    STATUS_CHOICES = [
        (STATUS_PENDING, "待审核"),
        (STATUS_APPROVED, "已通过"),
    ]
    asset = models.ForeignKey(Asset, on_delete=models.SET_NULL, null=True, blank=True,
                              verbose_name="关联资产")
    code = models.CharField("资产编号", max_length=50)
    name = models.CharField("设备名称", max_length=100)
    category = models.CharField("资产分类", max_length=50, blank=True)
    applicant = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="申请人")
    applicant_name = models.CharField("姓名", max_length=50, blank=True)
    quantity = models.PositiveIntegerField("数量", default=1)
    borrow_date = models.DateField("领用日期", auto_now_add=True)
    remark = models.CharField("领用备注", max_length=200, blank=True)
    status = models.CharField("审核状态", max_length=10, choices=STATUS_CHOICES,
                              default=STATUS_PENDING)
    created_at = models.DateTimeField("提交时间", auto_now_add=True)

    class Meta:
        verbose_name = "领用记录"
        verbose_name_plural = "领用记录"
        ordering = ["-id"]

    def __str__(self):
        return f"{self.name} - {self.applicant_name} - {self.get_status_display()}"
