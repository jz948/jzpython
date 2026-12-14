"""assets 应用路由。"""
from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("", views.dashboard, name="dashboard"),
    path("assets/", views.asset_list, name="asset_list"),
    path("assets/add/", views.asset_create, name="asset_add"),
    path("assets/<int:pk>/edit/", views.asset_edit, name="asset_edit"),
    path("assets/<int:pk>/delete/", views.asset_delete, name="asset_delete"),
    path("assets/<int:pk>/", views.asset_detail, name="asset_detail"),
    path("borrows/", views.borrow_list, name="borrow_list"),
    path("borrows/<int:pk>/delete/", views.borrow_delete, name="borrow_delete"),
    path("profile/", views.profile, name="profile"),
]
