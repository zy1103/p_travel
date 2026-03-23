import random
import json
import re
import numpy as np
import pandas as pd
from django.http import JsonResponse, HttpResponse
from django.db.models import Count, Q
from datetime import datetime, timezone
from django.shortcuts import render
from django.db.models import Avg
from .models import *


# 渲染登录界面
def toLogin_view(request):
    return render(request, 'login.html')


# 渲染主页面
def shoujianmian_view(request):
    context = {
        'username': request.session.get('username', '用户')
    }
    return render(request, 'shoujianmian.html', context)

# 渲染主页面
def search_view(request):
    context = {
        'username': request.session.get('username', '用户')
    }
    return render(request, 'search.html', context)

def favorites_view(request):
    context = {
        'username': request.session.get('username', '用户')
    }
    return render(request, 'favorites.html', context)

def profile_view(request):
    context = {
        'username': request.session.get('username', '用户'),
        'email': request.session.get('email', '邮箱'),
        'userid': request.session.get('userid', '用户id'),
        'number': request.session.get('number', '电话')
    }
    return render(request, 'profile.html', context)


# 登录界面操作
def Login_view(request):
    if request.method == 'POST':
        u = request.POST.get("user", '')
        p = request.POST.get("pwd", '')

        if u and p:
            c = Userinfo.objects.filter(username=u, password=p).count()
            if c >= 1:
                # 登录成功，跳转到首界面页面
                ui = Userinfo.objects.filter(username=u, password=p).first()
                userid = ui.userid
                email = ui.email
                number = ui.number
                request.session['username'] = u
                request.session['userid'] = userid
                request.session['email'] = email
                request.session['number'] = number
                context = {'username': u}
                context = {'userid': userid}
                context = {'email': email}
                context = {'number': number}
                return render(request, 'shoujianmian.html', context)
            else:
                return HttpResponse("账号密码错误！")
        else:
            return HttpResponse("请输入正确的账号和密码！")
    else:
        # GET请求时返回登录页面
        return render(request, 'login.html')


# 渲染注册界面
def toregister_view(request):
    return render(request, 'register.html')


def update_register_view(request):
    userid = request.POST.get("userid", '')
    phone = request.POST.get("number", '')
    email = request.POST.get("email", '')

    if not phone:
        context = {
            'username': request.session.get('username', '用户'),
            'email': request.session.get('email', '邮箱'),
            'userid': request.session.get('userid', '用户id'),
            'number': request.session.get('number', '电话'),
            'msg': '电话号码不能为空'
        }
        return render(request, 'profile.html', context)

    elif not re.match(r'^1[3-9]\d{9}$', phone):  # Basic Chinese mobile number validation

        context = {
            'username': request.session.get('username', '用户'),
            'email': request.session.get('email', '邮箱'),
            'userid': request.session.get('userid', '用户id'),
            'number': request.session.get('number', '电话'),
            'msg': '请输入有效的手机号码'
        }
        return render(request, 'profile.html', context)

    if not email:
        context = {
            'username': request.session.get('username', '用户'),
            'email': request.session.get('email', '邮箱'),
            'userid': request.session.get('userid', '用户id'),
            'number': request.session.get('number', '电话'),
            'msg': '邮箱不能为空'
        }
        return render(request, 'profile.html', context)
    elif not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
        context = {
            'username': request.session.get('username', '用户'),
            'email': request.session.get('email', '邮箱'),
            'userid': request.session.get('userid', '用户id'),
            'number': request.session.get('number', '电话'),
            'msg': '请输入有效的邮箱地址'
        }
        return render(request, 'profile.html', context)

    try:
        # Try to get existing user
        user = Userinfo.objects.get(userid=userid)
        # Update fields
        user.email = email
        user.number = phone
        user.save()
        request.session['email'] = email
        request.session['number'] = phone
        context = {
            'username': request.session.get('username', '用户'),
            'email': request.session.get('email', '邮箱'),
            'userid': request.session.get('userid', '用户id'),
            'number': request.session.get('number', '电话'),
            'msg': '修改成功'
        }
        return render(request, 'profile.html', context)
    except Userinfo.DoesNotExist:
        context = {
            'username': request.session.get('username', '用户'),
            'email': request.session.get('email', '邮箱'),
            'userid': request.session.get('userid', '用户id'),
            'number': request.session.get('number', '电话'),
            'msg': '用户ID不存在'
        }
        return render(request, 'profile.html', context)
    except Exception as e:
        context = {
            'username': request.session.get('username', '用户'),
            'email': request.session.get('email', '邮箱'),
            'userid': request.session.get('userid', '用户id'),
            'number': request.session.get('number', '电话'),
            'msg': '更新过程中发生错误'
        }
        return render(request, 'profile.html', context)

# 点击注册做的逻辑判断
def register_view(request):
    u = request.POST.get("user", '')
    p = request.POST.get("pwd", '')
    phone = request.POST.get("phone", '')
    email = request.POST.get("email", '')

    if not phone:
        return HttpResponse("电话号码不能为空！")

    elif not re.match(r'^1[3-9]\d{9}$', phone):
        return HttpResponse("请输入有效的手机号码！")

    if not email:
        return HttpResponse("邮箱不能为空！")
    elif not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
        return HttpResponse("请输入有效的邮箱地址！")


    if u and p:
        user = Userinfo(userid=(random.choice('0123456789')), username=u, password=p,email=email, number=phone)
        user.save()
        return HttpResponse("""
            <!DOCTYPE html>
            <html>
            <head>
                <title>注册成功</title>
                <meta http-equiv="refresh" content="5;url=/polls/" />
            </head>
            <body>
                <p>注册成功！5秒后将自动跳转到登录页面...</p>
                <p>如果未自动跳转，请<a href="/polls/">点击这里</a></p>
            </body>
            </html>
        """)
    else:
        return HttpResponse("请输入完整的账号和密码！")


# 辅助函数：计算贝叶斯评分
def calculate_ratings(products_queryset):
    # 转换为DataFrame
    df = pd.DataFrame.from_records(products_queryset.values(
        'id', 'platform', 'product_name', 'product_type',
        'product_description', 'price', 'departure_date', 'area',
        'score', 'member', 'sell'
    ))

    if df.empty:
        return []

    # 处理sell字段（从字符串转换为数值）
    df['sell'] = pd.to_numeric(df['sell'], errors='coerce').fillna(0)

    # 计算可信度常数(平均评分人数)
    C = df['member'].mean()
    global_mean = df['score'].mean()

    # 计算质量分(贝叶斯平均)
    df['quality_score'] = (C * global_mean + df['member'] * df['score']) / (C + df['member'])

    # 计算销量分(对数标准化)
    max_sell = df['sell'].max()
    if max_sell > 0:
        df['sell_score'] = np.log(df['sell'] + 1) / np.log(max_sell + 1) * (df['score'].max() - df['score'].min())
    else:
        df['sell_score'] = 0

    # 综合评分(质量70% + 销量30%)
    df['composite_score'] = 0.7 * df['quality_score'] + 0.3 * df['sell_score']

    # 按5分制标准化
    max_score = df['composite_score'].max()
    if max_score > 0:
        df['final_rating'] = df['composite_score'] / max_score * 5
    else:
        df['final_rating'] = 0

    # 格式化评分到小数点后2位
    df['final_rating'] = df['final_rating'].round(2)

    return df.to_dict('records')


# 旅游产品统计
def travel_stats(request):
    stats = {
        'total_products': TravelProducts.objects.count(),
        'destinations': TravelProducts.objects.values('area').distinct().count(),
        'cities': TravelProducts.objects.values('area').distinct().count()
    }
    return JsonResponse(stats)


# 旅游地图数据
def travel_map_data(request):
    province_mapping = {
        "北京": "北京市",
        "天津": "天津市",
        "河北": "河北省",
        "山西": "山西省",
        "内蒙古": "内蒙古自治区",
        "辽宁": "辽宁省",
        "吉林": "吉林省",
        "黑龙江": "黑龙江省",
        "上海": "上海市",
        "江苏": "江苏省",
        "浙江": "浙江省",
        "安徽": "安徽省",
        "福建": "福建省",
        "江西": "江西省",
        "山东": "山东省",
        "河南": "河南省",
        "湖北": "湖北省",
        "湖南": "湖南省",
        "广东": "广东省",
        "广西": "广西壮族自治区",
        "海南": "海南省",
        "重庆": "重庆市",
        "四川": "四川省",
        "贵州": "贵州省",
        "云南": "云南省",
        "西藏": "西藏自治区",
        "陕西": "陕西省",
        "甘肃": "甘肃省",
        "青海": "青海省",
        "宁夏": "宁夏回族自治区",
        "新疆": "新疆维吾尔自治区",
        "台湾": "台湾省",
        "香港": "香港特别行政区",
        "澳门": "澳门特别行政区"
    }
    data = TravelProducts.objects.values('area').annotate(
        value=Count('id')
    ).order_by('-value')
    map_data = [{'name': province_mapping.get(item['area']), 'value': item['value']} for item in data]
    return JsonResponse(map_data, safe=False)


# 旅游图表数据
def travel_chart_data(request):
    province = request.GET.get('area')
    if province:
        brand_data = TravelProducts.objects.values('platform').filter(area=province).annotate(
            count=Count('id')).order_by('-count')[:10]
        type_data = TravelProducts.objects.values('product_type').filter(area=province).annotate(
            count=Count('id')).order_by('-count')

        return JsonResponse({
            'brands': list(brand_data),
            'types': list(type_data)
        })
    else:
        brand_data = TravelProducts.objects.values('platform').annotate(
            count=Count('id')).order_by('-count')[:10]
        type_data = TravelProducts.objects.values('product_type').annotate(
            count=Count('id')).order_by('-count')

        return JsonResponse({
            'brands': list(brand_data),
            'types': list(type_data)
        })

def travel_price_chart_data(request):
    province = request.GET.get('area')
    if province:
        type_data = TravelProducts.objects.values('product_type').filter(area=province).annotate(
            average_price=Avg('price')  # Calculate average price for each type
        ).order_by('-average_price')  # Order by average price (highest first)

        processed_data = [
            {
                'type': item['product_type'],
                'average_price': float(item['average_price']) if item['average_price'] else 0
            }
            for item in type_data
        ]

        return JsonResponse({
            'types': processed_data
        })
    else:
        type_data = TravelProducts.objects.values('product_type').annotate(
            average_price=Avg('price')  # Calculate average price for each type
        ).order_by('-average_price')  # Order by average price (highest first)

        # Convert Decimal to float for JSON serialization
        processed_data = [
            {
                'type': item['product_type'],
                'average_price': float(item['average_price']) if item['average_price'] else 0
            }
            for item in type_data
        ]

        return JsonResponse({
            'types': processed_data
        })
    # type_data = TravelProducts.objects.values('product_type').annotate(
    #     count=Count('id')).order_by('-count')
    #
    # return JsonResponse({
    #     'types': list(type_data)
    # })


# 价格区间解析辅助函数
def parse_price_range(price_range):
    if price_range == '0-500':
        return 0, 500
    elif price_range == '501-2000':
        return 501, 2000
    elif price_range == '2001-5000':
        return 2001, 5000
    elif price_range == '5001+':
        return 5001, None
    return None, None


# 旅游产品列表（包含评分）
def travel_products(request):
    try:
        # 解析查询参数
        area = request.GET.get('area')
        price_range = request.GET.get('price_range')
        product_type = request.GET.get('product_type')
        platform = request.GET.get('platform')
        ids = request.GET.get('ids')

        # 构建查询条件
        query = Q()
        if area:
            query &= Q(area=area)
        if product_type:
            query &= Q(product_type=product_type)
        if platform:
            query &= Q(platform=platform)
        if ids:
            query &= Q(id__in=ids.split(','))

        # 处理价格区间
        if price_range:
            min_price, max_price = parse_price_range(price_range)
            if min_price is not None:
                query &= Q(price__gte=min_price)
            if max_price is not None:
                query &= Q(price__lte=max_price)

        # 获取产品查询集
        products = TravelProducts.objects.filter(query)

        # 计算评分
        rated_products = calculate_ratings(products)

        # 简化返回字段
        result = []
        for product in rated_products:
            result.append({
                'id': product['id'],
                'platform': product['platform'],
                'product_name': product['product_name'],
                'product_type': product['product_type'],
                'product_description': product['product_description'],
                'price': product['price'],
                'departure_date': product['departure_date'],
                'area': product['area'],
                'final_rating': product['final_rating']
            })

        return JsonResponse(result, safe=False)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


# 获取评分最高的产品
def top_rated_products(request):
    try:
        limit = int(request.GET.get('limit', 10))
        # 获取所有产品并计算评分
        all_products = TravelProducts.objects.all()
        rated_products = calculate_ratings(all_products)

        # 按评分排序并取前limit个
        rated_products_sorted = sorted(rated_products, key=lambda x: x['final_rating'], reverse=True)
        top_products = rated_products_sorted[:limit]

        # 简化返回字段
        simplified_products = []
        for product in top_products:
            simplified_products.append({
                'id': product['id'],
                'product_name': product['product_name'],
                'platform': product['platform'],
                'final_rating': product['final_rating'],
                'area': product['area'],
                'price': product['price']
            })

        return JsonResponse(simplified_products, safe=False)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


# 收藏相关视图
def user_favorites(request):
    if not request.session.get('userid'):
        return JsonResponse([], safe=False)
#查找该用户名下的收藏产品信息
    favorite_ids = UserFavorite.objects.filter(
        userid=request.session['userid']
    ).values_list('product_id', flat=True)
#返回产品信息列表
    if request.GET.get('ids'):
        requested_ids = request.GET.get('ids').split(',')
        favorite_ids = [id for id in favorite_ids if str(id) in requested_ids]

    return JsonResponse(list(favorite_ids), safe=False)


def toggle_favorite(request):
    if not request.session.get('userid'):
        return JsonResponse({'status': 'error', 'message': '未登录'}, status=401)
#登录成功返回该用户信息，包括收藏的产品信息
    try:
        data = json.loads(request.body)
        product_id = data.get('product_id')
        is_favorite = data.get('is_favorite')

        if is_favorite:
            UserFavorite.objects.get_or_create(
                userid=request.session['userid'],
                product_id=product_id,
                created_at=datetime.now()
            )
        else:
            UserFavorite.objects.filter(
                userid=request.session['userid'],
                product_id=product_id
            ).delete()

        return JsonResponse({'status': 'success'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


# 用户资料视图
def user_profile(request):
    if not request.session.get('userid'):
        return JsonResponse({}, status=401)

    try:
        user = Userinfo.objects.get(userid=request.session['userid'])
        return JsonResponse({
            'register_time': user.created_at.strftime('%Y-%m-%d') if hasattr(user, 'created_at') else '未知',
            'last_login': datetime.now().strftime('%Y-%m-%d %H:%M')
        })
    except Userinfo.DoesNotExist:
        return JsonResponse({}, status=404)


# 退出登录
def logout(request):
    request.session.flush()
    return JsonResponse({'status': 'success'})

