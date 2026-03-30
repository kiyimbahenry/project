from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('search/', views.search_professionals, name='search'),
    path('professional/<int:pk>/', views.professional_detail, name='professional_detail'),
    path('my-services/', views.my_services, name='my_services'),
    path('update-service/<int:service_id>/<str:status>/', views.update_service_status, name='update_service_status'),
    path('add-review/<int:service_id>/', views.add_review, name='add_review'),
]
