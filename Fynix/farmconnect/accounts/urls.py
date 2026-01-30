from django.urls import path
from . import views

urlpatterns = [
    path('buyer/', views.buyer_dashboard, name='buyer_dashboard'),
    path('farmer/', views.farmer_dashboard, name='farmer_dashboard'),

    path('chat/', views.chat_view, name='chat'),
    path('orders/', views.order_history, name='orders'),
    path('payment/', views.payment, name='payment'),

    path('logout/', views.logout_view, name='logout'),
]
