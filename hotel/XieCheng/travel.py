from DrissionPage import ChromiumOptions
path =r'C:\Program Files\Google\Chrome\Application\chrome.exe'
ChromiumOptions().set_browser_path(path).save()
import json
import csv

from DrissionPage import ChromiumPage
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
    'bst_url',
    'departure_date',
    'area',


])
csv_writer.writeheader()
dp=ChromiumPage()
#监听
dp.listen.start('productSearch')
a = dp.get('https://vacations.ctrip.com/list/whole/sc1.html?from=do&st=%E4%B8%8A%E6%B5%B7&sv=%E4%B8%8A%E6%B5%B7&startcity=1')

resp=dp.listen.wait()# 它在这阻塞住了，不往下执行了
json_data=resp.response.body
#print(json_data)
productList = json_data['products']


products_info = []
counter = 1
for product in productList:
    product_info = {
        'id': '',
        'platform':'携程',
        'product_name':product['basicInfo']['mainName'],
        'product_type': product['basicInfo']['extras']['TYPE_NAME'],
        'product_description':product['basicInfo']['name'],
        'price':product['priceInfo']['price'],
        'sell': product.get('statistics', {}).get('orderInfo', {}).get('touristCounts', {}).get('TotalDesc', '0人').replace('已售', '').replace('人', ''),
        # 修改后的代码应该这样处理：
        'score': product['statistics'].get('commentInfo', {}).get('score', 0),
        'member': product['statistics'].get('commentInfo', {}).get('count', 0),
        'bst_url' :product['basicInfo']['detailUrl']['BST'],
        'departure_date': '2025.05.15',
        'area': '上海',


        }
    products_info.append(product_info)
    counter += 1
    csv_writer.writerow(product_info)
    for info in products_info:
        print(info)