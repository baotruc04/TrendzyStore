from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),  # login_view
    path('cart/', views.cart, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('update-item/', views.updateItem, name='update_item'),
    path('logout/', auth_views.LogoutView.as_view(template_name='app/logout.html'), name='logout'),

    # Các route xuất file
    path('export/csv/', views.export_users_csv, name='export_users_csv'),
    path('export/excel/', views.export_users_excel, name='export_users_excel'),
    path('export/pdf/', views.export_users_pdf, name='export_users_pdf'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)