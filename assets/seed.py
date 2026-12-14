"""演示数据初始化（幂等）：迁移后自动执行。"""
from django.db import transaction


def seed_demo(sender, **kwargs):
    from .models import User, Asset

    with transaction.atomic():
        # 管理员 abo / abo
        if not User.objects.filter(username="abo").exists():
            User.objects.create_superuser(
                username="abo", password="abo", email="",
                role=User.ROLE_ADMIN, name="管理员",
            )
        # 员工 用户1 / 123456
        if not User.objects.filter(username="用户1").exists():
            User.objects.create_user(
                username="用户1", password="123456", email="",
                role=User.ROLE_STAFF, name="姓名1", phone="13823888881",
            )

        devices = [
            ("ZC-2021-0001", "笔记本电脑", "办公电子设备"),
            ("ZC-2021-0002", "投影仪", "办公电子设备"),
            ("ZC-2021-0003", "办公桌椅", "办公家具"),
            ("ZC-2021-0004", "打印机", "办公电子设备"),
            ("ZC-2021-0005", "服务器", "网络设备"),
            ("ZC-2021-0006", "摄像机", "安防设备"),
        ]
        for code, name, category in devices:
            if not Asset.objects.filter(code=code).exists():
                Asset.objects.create(
                    code=code, name=name, category=category,
                    remark=f"{name}演示资产",
                )
