from django.urls import path
from . import views
# from app_general import views

urlpatterns = [
    path('',views.home,name='home'),
    path('about',views.about,name='about')
]