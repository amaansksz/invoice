from django.urls import path

from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('settings/', views.settings_page, name='settings_page'),
    path('stones/<int:pk>/edit/', views.stone_edit, name='stone_edit'),
    path('stones/<int:pk>/delete/', views.stone_delete, name='stone_delete'),
    path('invoices/new/', views.invoice_create, name='invoice_create'),
    path('invoices/<int:pk>/', views.invoice_detail, name='invoice_detail'),
]
