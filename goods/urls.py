
from django.urls import path,include
from . import views


urlpatterns = [
    path('', views.laptop,name='laptop' ),
    path('laptop_detail/<int:pk>/', views.laptop_detail,name='laptop_detail' ),
    path('console', views.console,name='console' ),
    path('console_detail/<int:pk>/', views.console_detail,name='console_detail' ),
    path('phone', views.phone,name='phone' ),
    path('phone_detail/<int:pk>/', views.phone_detail,name='phone_detail' ),
    path('search/', views.search, name='search')
]