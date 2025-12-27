from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('api/metrics/', views.metrics_api, name='metrics_api'),
    path('resume/', views.resume_download, name='resume_download'),
    path('gallery/', views.gallery_view, name='gallery'),
]
