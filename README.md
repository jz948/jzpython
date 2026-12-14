# 资产管理系统（Django）

基于 Python + Django 的资产管理系统，本地 SQLite 数据库，**开箱即用**，无需额外配置数据库。

## 一、环境准备

1. 安装 Python 3.10+（建议 3.11 / 3.12）。
2. 安装 Django（任意一种方式）：

```bash
pip install django
```

若项目根目录有 `requirements.txt`：

```bash
pip install -r requirements.txt
```

## 二、在 VS Code 中运行

1. 用 VS Code 打开本文件夹（`AssetManageWeb`）。
2. 选择 Python 解释器：按 `Ctrl+Shift+P` → 输入 `Python: Select Interpreter` → 选择已安装 Django 的解释器。
3. 打开集成终端（`Ctrl+`` `），执行：

```bash
python manage.py migrate
python manage.py runserver 127.0.0.1:8001
```

4. 浏览器打开 <http://127.0.0.1:8001/>。

> 默认端口 8000 常被酷狗音乐等软件占用（会报 `You don't have permission to access that port`），因此本项目统一改用 8001。若 8001 也被占用，可换成 8080 或 8899：`python manage.py runserver 127.0.0.1:8080`。

> 也可以直接按 `F5`，使用内置的运行配置（`.vscode/launch.json`）一键启动。

首次 `migrate` 会自动初始化演示账号与 6 条资产数据。

## 三、演示账号

| 角色 | 用户名 | 密码 |
|------|--------|------|
| 管理员 | abo | abo |
| 员工 | 用户1 | 123456 |

登录时请选择与账号对应的角色。

## 四、功能说明

- **管理员**：数据概览、资产信息（新建/编辑/删除）、资产领用（查看员工申请、删除）、个人中心。
- **员工**：数据概览、资产信息（查看、申请领用）、个人中心。
- 员工在资产详情中提交领用申请后，记录会立即出现在管理员的「资产领用」列表中（状态：待审核）；员工无新建/编辑/删除资产及查看领用记录的权限。
- 所有数据保存在根目录 `db.sqlite3`，无需 MySQL 等外部服务。

## 五、目录结构

```
AssetManageWeb/
├── manage.py              命令行入口
├── requirements.txt       依赖
├── assetms/               项目配置（settings/urls/wsgi/asgi）
├── assets/                业务应用
│   ├── models.py          数据模型（User/Asset/BorrowRecord）
│   ├── views.py           视图与权限控制
│   ├── forms.py           表单
│   ├── seed.py            演示数据初始化
│   ├── urls.py            路由
│   ├── templates/         页面模板
│   └── static/            样式
└── db.sqlite3             本地数据库（migrate 后生成）
```
