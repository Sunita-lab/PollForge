from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('<int:poll_id>/', views.poll_detail, name='poll_detail'),
    path('<int:poll_id>/vote/<int:option_id>/', views.vote, name='vote'),
]