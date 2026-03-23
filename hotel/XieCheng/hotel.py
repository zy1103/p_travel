import csv

from DrissionPage import ChromiumOptions
path =r'C:\Program Files\Google\Chrome\Application\chrome.exe'
ChromiumOptions().set_browser_path(path).save()

from DrissionPage import ChromiumPage
#创建文件对象保存数据
f=open('data.csv',mode='w',encoding='utf-8',newline='')
csv_writer=csv.DictWriter(f,fieldnames=[
    '名字',
    '价格',
    '位置',
    '附件商圈',
    '星级',
    '评分',
    '评论条数',
    '标签',
])
csv_writer.writeheader()

dp=ChromiumPage()
#监听
dp.listen.start('json/fetchHotelList')
a = dp.get('https://hotels.ctrip.com/hotels/list?countryId=1&city=2&provinceId=0&checkin=2025/03/12&checkout=2025/03/20&optionId=2&optionType=City&directSearch=0&display=%E4%B8%8A%E6%B5%B7&crn=1&adult=1&children=0&searchBoxArg=t&travelPurpose=0&ctm_ref=ix_sb_dl&domestic=1&')
#for循环模仿网页下拉操作进行翻页
for page in range(1,4):
    print(f'正在采集第{page}页的数据内容')



    resp=dp.listen.wait()# 它在这阻塞住了，不往下执行了
    json_data=resp.response.body
    #print(json_data)

    #解析数据

    hotelList = json_data['data']['hotelList']

    # 创建一个空列表，用于存储提取的酒店信息
    hotels_info = []

    # 使用 for 循环遍历列表中的每个元素
    for hotel in hotelList:
    # 提取具体数据内容，保存到字典里面
        hotel_info = {
            '名字': hotel['hotelInfo']['nameInfo']['name'],
            '价格': hotel['hotelInfo']['hotelCategory']['categoryId'],
            '位置':hotel['hotelInfo']['positionInfo']['cityName'],
            '附件商圈':hotel['hotelInfo']['positionInfo']['positionDesc'],
            '星级':hotel['hotelInfo']['hotelStar']['star'],
            '评分':hotel['hotelInfo']['commentInfo']['commentScore'],
            '评论条数':hotel['hotelInfo']['commentInfo']['commenterNumber'],

            '标签': ', '.join(
            comment['tagTitle'] for comment in hotel['hotelInfo']['commentInfo'].get('oneSentenceComment', [])
            if comment.get('tagTitle')  # 确保 tagTitle 存在
        )

        }
        # 将提取的酒店信息添加到列表中
        hotels_info.append(hotel_info)
        csv_writer.writerow(hotel_info )

    # 打印提取的酒店信息
    for info in hotels_info:
        print(info)

    dp.scroll.to_bottom()