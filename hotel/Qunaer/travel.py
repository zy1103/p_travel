import json
import parsel
from bs4 import BeautifulSoup
from DrissionPage import ChromiumOptions, ChromiumPage
import re
import csv


b=open('travel_data.csv',mode='w',encoding='utf-8',newline='')
csv_writer=csv.DictWriter(b,fieldnames=[
    'id',
    'platform',
    'product_name',
    'product_type',
    'product_description',
    'price',
    'sell',
    'score',
    'member',
    'departure_date',
    'area',
])
csv_writer.writeheader()
#import sys
#import io
#sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
# 设置浏览器路径
path = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
ChromiumOptions().set_browser_path(path).save()
# 创建 ChromiumPage 实例
dp = ChromiumPage()
# 开始监听
dp.listen.start('index.ph')
# 获取网页内容
dp.get('https://tuan.qunar.com/vc/index.php?category=all&function=%E8%87%AA%E7%94%B1%E8%A1%8C&cities=%E4%B8%BD%E6%B1%9F')
# 等待响应
resp = dp.listen.wait()
html_data = resp.response.body

selector=parsel.Selector(text=html_data)
scripts = selector.css("script")
Nine_script = selector.xpath("//script[9]/text()").get()

match = re.search(r'pageLoader\(({.*?})\);', Nine_script)
if match:
    json_str = match.group(1)
    data = json.loads(json_str)

travel_data=data["html"]

soup = BeautifulSoup(travel_data, 'html.parser')

# 查找所有旅游项目的li标签
tour_items = soup.select('div.list_cp ul.cf li')
counter = 1

# 遍历每个旅游项目，提取价格、描述和标题
for item in tour_items:
    # 提取价格
    price_span = item.select_one('span.cash em')
    price = price_span.text if price_span else 'N/A'

    # 提取描述
    desc_div = item.select_one('div.sm')
    desc = desc_div['title'] if desc_div and 'title' in desc_div.attrs else 'N/A'

    buy_span = item.select_one('span.buy em')  # 定位到 <em> 标签
    purchased_count = buy_span.text.strip() if buy_span else '0'  # 提取纯数字，若无则返回 '0'

    # 提取标题
    title_div = item.select_one('div.nm')
    title = title_div['title'] if title_div and 'title' in title_div.attrs else 'N/A'

    type_div = item.select_one('div.type_gt')
    tour_type = type_div.text.strip() if type_div else 'N/A'

    # 打印结果
    # 构建字典并输出
    tour_data = {
        'id':'',
        'platform': '去哪儿',
        'product_name': title ,
        'product_type': tour_type,
        'product_description': desc,
        'price': price,
        'sell':purchased_count,
        'score':'0',
        'member': '0',
        'departure_date': '2025.05.15',
        'area':'云南',
    }
    print(tour_data)
    counter += 1
    csv_writer.writerow(tour_data)