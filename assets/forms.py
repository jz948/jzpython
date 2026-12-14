"""表单定义。"""
from django import forms
from .models import Asset, User


class LoginForm(forms.Form):
    username = forms.CharField(
        label="用户名",
        widget=forms.TextInput(attrs={"placeholder": "请输入用户名", "autocomplete": "username"}),
    )
    password = forms.CharField(
        label="密码",
        widget=forms.PasswordInput(attrs={"placeholder": "请输入密码", "autocomplete": "current-password"}),
    )
    role = forms.ChoiceField(
        label="角色",
        choices=[("admin", "管理员"), ("staff", "员工")],
        widget=forms.RadioSelect,
    )


class AssetForm(forms.ModelForm):
    class Meta:
        model = Asset
        fields = ["code", "name", "category", "remark"]
        labels = {
            "code": "资产编号",
            "name": "设备名称",
            "category": "资产分类",
            "remark": "备注说明",
        }
        widgets = {
            "code": forms.TextInput(attrs={"placeholder": "例如 ZC-2021-0007"}),
            "name": forms.TextInput(attrs={"placeholder": "请输入设备名称"}),
            "category": forms.TextInput(attrs={"placeholder": "请输入资产分类"}),
            "remark": forms.Textarea(attrs={"rows": 3, "placeholder": "选填"}),
        }


class ApplyForm(forms.Form):
    remark = forms.CharField(
        label="领用备注", required=False,
        widget=forms.Textarea(attrs={"rows": 3, "placeholder": "选填"}),
    )
