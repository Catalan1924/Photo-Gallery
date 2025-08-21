from django.urls import path
from . import views

app_name = 'gallery'

urlpatterns = [
    path('', views.home, name='home'),
    path('upload/', views.upload_photo, name='upload_photo'),
    path('photos/<int:pk>/', views.photo_detail, name='photo_detail'),
    path('tags/<str:tag_name>/', views.photos_by_tag, name='photos_by_tag'),
]