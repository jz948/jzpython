"""视图：登录、仪表盘、资产 CRUD、领用申请、个人中心。"""
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .forms import ApplyForm, AssetForm, LoginForm
from .models import Asset, BorrowRecord, User


def is_admin(user):
    return user.is_authenticated and user.is_admin


def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = LoginForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        username = form.cleaned_data["username"]
        password = form.cleaned_data["password"]
        role = form.cleaned_data["role"]
        user = authenticate(request, username=username, password=password)
        if user is None:
            messages.error(request, "用户名或密码错误")
        elif user.role != role:
            messages.error(request, "所选角色与账号不符，请重新选择")
        else:
            login(request, user)
            messages.success(request, f"欢迎回来，{user.name or user.username}")
            return redirect("dashboard")
    return render(request, "login.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect("login")


@login_required
def dashboard(request):
    asset_count = Asset.objects.count()
    borrow_count = BorrowRecord.objects.count()
    pending_count = BorrowRecord.objects.filter(status=BorrowRecord.STATUS_PENDING).count()
    my_borrows = BorrowRecord.objects.filter(applicant=request.user).count()
    recent = BorrowRecord.objects.select_related("applicant")[:6]
    return render(request, "dashboard.html", {
        "asset_count": asset_count,
        "borrow_count": borrow_count,
        "pending_count": pending_count,
        "my_borrows": my_borrows,
        "recent": recent,
    })


@login_required
def asset_list(request):
    key = request.GET.get("key", "").strip()
    qs = Asset.objects.all()
    if key:
        qs = qs.filter(code__icontains=key) | qs.filter(name__icontains=key) | qs.filter(category__icontains=key)
    return render(request, "asset_list.html", {"assets": qs, "key": key})


@login_required
@user_passes_test(is_admin, login_url="dashboard")
def asset_create(request):
    form = AssetForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "资产已新建")
        return redirect("asset_list")
    return render(request, "asset_form.html", {"form": form, "title": "新建资产"})


@login_required
@user_passes_test(is_admin, login_url="dashboard")
def asset_edit(request, pk):
    asset = get_object_or_404(Asset, pk=pk)
    form = AssetForm(request.POST or None, instance=asset)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "修改已保存")
        return redirect("asset_list")
    return render(request, "asset_form.html", {"form": form, "title": "编辑资产", "asset": asset})


@login_required
@user_passes_test(is_admin, login_url="dashboard")
def asset_delete(request, pk):
    asset = get_object_or_404(Asset, pk=pk)
    if request.method == "POST":
        asset.delete()
        messages.success(request, "资产已删除")
        return redirect("asset_list")
    return render(request, "confirm_delete.html", {"asset": asset})


@login_required
def asset_detail(request, pk):
    asset = get_object_or_404(Asset, pk=pk)
    form = ApplyForm(request.POST or None)
    if request.method == "POST" and not request.user.is_admin:
        if form.is_valid():
            BorrowRecord.objects.create(
                asset=asset,
                code=asset.code,
                name=asset.name,
                category=asset.category,
                applicant=request.user,
                applicant_name=request.user.name or request.user.username,
                remark=form.cleaned_data["remark"],
            )
            messages.success(request, "申请成功！已上交至管理员的「资产领用」列表")
            return redirect("asset_detail", pk=asset.pk)
    return render(request, "asset_detail.html", {"asset": asset, "form": form})


@login_required
@user_passes_test(is_admin, login_url="dashboard")
def borrow_list(request):
    key = request.GET.get("key", "").strip()
    qs = BorrowRecord.objects.select_related("applicant")
    if key:
        qs = qs.filter(name__icontains=key) | qs.filter(code__icontains=key) | qs.filter(applicant_name__icontains=key)
    return render(request, "borrow_list.html", {"records": qs, "key": key})


@login_required
@user_passes_test(is_admin, login_url="dashboard")
def borrow_delete(request, pk):
    record = get_object_or_404(BorrowRecord, pk=pk)
    if request.method == "POST":
        record.delete()
        messages.success(request, "记录已删除")
        return redirect("borrow_list")
    return render(request, "confirm_delete.html", {"record": record})


@login_required
def profile(request):
    return render(request, "profile.html", {"profile_user": request.user})
