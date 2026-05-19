# 接口自动化测试框架（pytest + requests）

这是一个用于学习和展示的接口自动化测试项目，基于 `pytest`、`requests`、`allure-pytest` 和 `pytest-html` 搭建。项目按接口封装、公共工具、测试数据、测试用例进行分层，适合作为实习投递时展示自动化测试基础能力的作品。

## 项目结构

```text
.
├── api/                 # 接口封装层
├── common/              # 公共配置、请求封装、日志工具
├── data/                # 测试数据
├── testcases/           # 接口测试用例
├── reports/             # 测试报告输出目录
├── conftest.py          # pytest fixture
├── db_connect.py        # 数据库连接检查入口
├── run.py               # 本地测试运行入口
├── pytest.ini           # pytest 配置
├── requirements.txt     # 项目依赖
└── .github/workflows/   # GitHub Actions CI
```

## 快速开始

1. 创建并激活虚拟环境。

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

2. 安装依赖。

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

3. 运行接口测试。

```bash
python -m pytest -m api
```

4. 生成 HTML 报告。

```bash
python -m pytest -m api --html=reports/report.html --self-contained-html
```

5. 生成 Allure 原始结果。

```bash
python -m pytest -m api --alluredir=reports/allure-results
```

## 环境变量

项目支持从系统环境变量或 `.env` 文件读取配置。可以复制 `.env.example` 为 `.env` 后按需修改。

| 变量 | 说明 | 默认值 |
| --- | --- | --- |
| `BASE_URL` | 接口测试基础地址 | `https://jsonplaceholder.typicode.com` |
| `DB_HOST` | MySQL 主机 | `127.0.0.1` |
| `DB_PORT` | MySQL 端口 | `3306` |
| `DB_USER` | MySQL 用户名 | `root` |
| `DB_PASSWORD` | MySQL 密码 | 空 |
| `DB_NAME` | MySQL 数据库名 | `test_db` |

数据库测试已标记为 `db`。如果没有配置 `DB_PASSWORD`，数据库用例会自动跳过，避免在无数据库环境中误失败。

## CI

项目使用 GitHub Actions 在 push 和 pull request 时自动执行接口测试，并上传 `pytest-html` 报告和 Allure 原始结果。CI 默认运行 `api` 标记用例，不依赖本地 MySQL。
