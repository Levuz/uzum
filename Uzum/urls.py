# from django.urls import path
# from .views import *
# from . import views
# urlpatterns = [
#     
#     
#     path('', views.product_list, name='product_list'),
#     path('load-products/', views.load_products, name='load_products'),

#     path('products/', views.product_list, name='products'),
# ]
# from django.urls import path
# from . import views
# 

# # urlpatterns = [
# #     
# #     path('', views.post_list, name='post_list'),
# # ]
# from django.urls import path
# from . import views

# urlpatterns = [
#     path('', views.post_list, name='post_list'),
#     path('load-more/', views.load_more, name='load_more'),
#     
# ]
from django.urls import path
from . import views
from .views import *
urlpatterns = [
    path("navigation/", navigation, name="navigation"),
    path("footer/", footer, name="footer"),
    path('post_list/', post_list, name='post_list'),
    path("index/", index, name="index"),
    path("", home, name="home"),
]