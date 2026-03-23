import json
from DrissionPage import ChromiumOptions, ChromiumPage
from bs4 import NavigableString
from bs4 import BeautifulSoup
import html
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


# 设置浏览器路径
path = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
ChromiumOptions().set_browser_path(path).save()

# 创建 ChromiumPage 实例
dp = ChromiumPage()

# 开始监听
dp.listen.start('yunnan/')

# 获取网页内容
dp.get('http://http://www.citsbj.com/lines/yunnan/')

# 等待响应
resp = dp.listen.wait()  # 这里会阻塞，直到收到响应
json_data = resp.response.body
print(json_data)
#print("数据类型:", type(json_data))
soup = BeautifulSoup(json_data, 'html.parser')

tours = []
for li in soup.select('.recomm-con ul li'):
    tour = {}
    tour['id'] = ''
    tour['platform'] = '中国旅游集团'

    # 提取旅游类型
    line_num = li.select_one('.line-num')
    if line_num:
        title_a = li.select_one('.info-box p.title a')
        if title_a:
            # 提取标题（排除em和font标签内容）
            title = ""
            for content in title_a.contents:
                if isinstance(content, NavigableString) and content.strip():
                    title += content.strip()
                elif content.name not in ['em', 'font']:
                    title += content.get_text(strip=True)
            tour['product_name'] = title.replace('\n', ' ').replace('\t', ' ').strip()

        tour_type = line_num.text.split('|')[0].strip()
        tour['product_type'] = tour_type


        # 提取特别赠送（更精确的定位方式）
        font_tag = title_a.find('font')
        if font_tag:
            # 处理转义字符并清理文本
            special_offer = html.unescape(font_tag.get_text(' ', strip=True))
            # 移除多余空格和换行
            tour['product_description'] = ' '.join(special_offer.split())
        else:
            tour['product_description'] = "暂无"
    else:
        tour['product_name'] = "暂无"
        tour['product_description'] = "暂无"

    # 提取价格（保持原有逻辑）
    price_tag = li.select_one('.price i')
    if price_tag:
        tour['price'] = price_tag.get_text(strip=True)
    else:
        price_text = li.select_one('.price')
        if price_text:
            price = re.search(r'\d+', price_text.get_text())
            tour['price'] = price.group() if price else None
        else:
            tour['price'] = "暂无"
    tour['sell']='0'
    tour['score'] = '0'
    tour['member'] = '0'
    tour['departure_date'] = '2025.04.22'
    tour['area'] = '福建'

    tours.append(tour)
    csv_writer.writerow(tour)

# 使用示例
# json_data = 您的HTML数据
# tours = parse_tours(json_data)
for tour in tours[:100]:
    print(tour)