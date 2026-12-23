import requests
import re

# 目标网址，可以填你搭的 DVWA 或 Pikachu 靶场地址
url = "http://127.0.0.1:8080/" 

# 常见的敏感信息正则规则
patterns = {
    "邮箱": r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
    "手机号": r'1[3-9]\d{9}',
    "身份证号": r'[1-9]\d{5}(18|19|20)\d{2}(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])\d{3}[\dXx]'
}

try:
    print(f"[*] 开始扫描: {url}")
    # 发送请求获取网页源码
    response = requests.get(url, timeout=5)
    response.encoding = 'utf-8'
    content = response.text

    # 挨个匹配规则
    for name, pattern in patterns.items():
        results = re.findall(pattern, content)
        if results:
            print(f"[+] 发现 {name}: {set(results)}")
        else:
            print(f"[-] 未发现 {name}")
            
except Exception as e:
    print(f"[!] 扫描出错: {e}")