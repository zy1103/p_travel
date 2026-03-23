from  django.urls import path , include
from . import  views
from django.conf import settings
from django.conf.urls import static

#from demo.demo.urls import urlpatterns

urlpatterns = [
    path('', views.toLogin_view),
    path('index/', views.Login_view),
    path('shoujianmian/', views.shoujianmian_view),
    path('search/', views.search_view),
    path('favorites/', views.favorites_view),
    path('profile/', views.profile_view),
    path('updateProfile/', views.update_register_view),
    path('register/', views.register_view),
    path('toregister/', views.toregister_view),
    #path('travel_map/', views.travel_map_view),

    # 数据接口
    path('travel_map_data/', views.travel_map_data),
    path('travel_stats/', views.travel_stats),
    path('travel_chart_data/', views.travel_chart_data),
    path('travel_price_chart_data/', views.travel_price_chart_data),
    path('travel_products/', views.travel_products),

    # 用户相关
    path('user_favorites/', views.user_favorites),
    path('toggle_favorite/', views.toggle_favorite),
    path('user_profile/', views.user_profile),
    path('logout/', views.logout),
]
