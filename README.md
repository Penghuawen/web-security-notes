# Web 安全学习笔记与工具

> 本人学习笔记与工具集合，所有靶场与脚本均在本地环境搭建，
> 仅用于安全学习与研究，请勿用于任何未授权的真实目标。

## 目录结构

- `dvwa/` — DVWA 靶场漏洞复现笔记
- `pikachu/` — Pikachu 靶场漏洞复现笔记
- `tools/` — 自研 Python 自动化检测脚本
- `reports/` — 渗透测试报告样例

## 漏洞复现清单

| 漏洞类型 | 难度覆盖 | 状态 |
|---------|---------|------|
| SQL 注入 | Low / Medium / High | 进行中 |
| 文件上传 | Low / Medium / High | 待开始 |
| XSS 反射型 | Low / Medium / High | 待开始 |
| XSS 存储型 | Low / Medium / High | 待开始 |
| 命令注入 | Low / Medium / High | 待开始 |
| 越权漏洞 | 水平 / 垂直 | 待开始 |

## 自研工具

### vuln-scanner

基于 Python 的轻量级漏洞检测脚本，包含三个模块：

1. **存活检测**：批量探测 URL 可用性，支持多线程并发
2. **SQL 注入检测**：基于时间盲注原理（SLEEP 延迟判断）
3. **目录爆破**：读取字典文件，通过状态码与响应长度识别有效路径

**使用方法**：
```bash
pip install -r requirements.txt
python scanner.py --target http://127.0.0.1:8080 --mode alive
python scanner.py --target http://127.0.0.1:8080/vuln/sqli --mode sqli
python scanner.py --target http://127.0.0.1:8080 --mode dir --wordlist dict.txt
