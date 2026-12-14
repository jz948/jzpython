"""assets 应用配置：迁移后自动初始化演示数据。"""
from django.apps import AppConfig


class AssetsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "assets"
    verbose_name = "资产管理"

    def ready(self):
        # 连接 post_migrate，迁移完成后写入演示数据（幂等）
        from django.db.models.signals import post_migrate
        from . import seed  # noqa: F401

        post_migrate.connect(seed.seed_demo, sender=self)
