from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('create/', views.create_poll, name='create_poll'),
    path('<int:poll_id>/options/', views.add_options, name='add_options'),
    path('<int:poll_id>/results/', views.results, name='results'),
    path('<int:poll_id>/', views.poll_detail, name='poll_detail'),
    path('<int:poll_id>/vote/<int:option_id>/', views.vote, name='vote'),
    
]