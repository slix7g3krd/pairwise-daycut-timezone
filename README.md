# pairwise-daycut-timezone

## 领域

应用开发

## 主题

日切与用户时区

## 说明

日界按用户时区、刷新按跨日事件、请求按合并去重。

## 目录

- `fullstack/__init__.py`
- `fullstack/daycut.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_daycut.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
