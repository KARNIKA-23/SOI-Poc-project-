from django.contrib import admin
from django.urls import path
from accounts import views
from django.views.generic import TemplateView
urlpatterns = [
    # ADMIN
    path('admin/', admin.site.urls),

    # AUTH
    path('', views.login_view, name='home'),   # 👈 HOME PAGE
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('select-role/', views.select_role, name='select_role'),
    path('logout/', views.logout_view, name='logout'),
    path('admin-login/', views.admin_login, name='admin_login'),
    path('admin-logout/', views.admin_logout, name='admin_logout'),

    # DASHBOARDS
    path('buyer/', views.buyer_dashboard, name='buyer_dashboard'),
    path('farmer/', views.farmer_dashboard, name='farmer_dashboard'),

    # FEATURES
    path('payment/', views.payment, name='payment'),
    path('chat/', views.chat_view, name='chat'),
    path('payment/', views.payment, name='payment'),   # ✅ STEP 4 ITHU
    path('orders/', views.order_history, name='orders'),

    path('logout/', views.logout_view, name='logout'),
]
from django.conf import settings
from django.conf.urls.static import static

urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
from django.conf import settings
from django.conf.urls.static import static

urlpatterns += static(
    settings.STATIC_URL,
    document_root=settings.BASE_DIR / "static"
)
urlpatterns += [
 path('buyer/', TemplateView.as_view(template_name='buyer_dashboard.html')),
 path('payment/', TemplateView.as_view(template_name='payment.html')),
 path('chat/', TemplateView.as_view(template_name='chat.html')),
 path('admin-login/', TemplateView.as_view(template_name='admin_login.html')),
]
