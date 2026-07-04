from django.urls import path
from core import views

app_name = 'core'

urlpatterns = [
    path('', views.index, name='index'),

    path('blog-info/', views.blog_info, name='blog_info'),

    path('buyer-forpass/', views.buyer_forpass, name='buyer_forpass'),
    path('buyer-login/', views.buyer_login, name='buyer_login'),
    path('buyer-profile/', views.buyer_profile, name='buyer_profile'),
    path('buyer-reg/', views.buyer_reg, name='buyer_reg'),
    path('buyer-request/', views.buyer_request, name='buyer_request'),

    path('create-project/', views.create_project, name='create_project'),
    path('create-request/', views.create_request, name='create_request'),

    path('final-buyer/', views.final_buyer, name='final_buyer'),
    path('final-seller/', views.final_seller, name='final_seller'),

    path('seller-forpass/', views.seller_forpass, name='seller_forpass'),
    path('seller-login/', views.seller_login, name='seller_login'),
    path('seller-profile/', views.seller_profile, name='seller_profile'),
    path('seller-reg/', views.seller_reg, name='seller_reg'),
]