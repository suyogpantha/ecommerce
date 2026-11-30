from django.urls import path
from .views import *
#from django.contrib.auth import viewa as auth_views
urlpatterns = [
    path('',home,name='home'),
    path('about/',about,name='about'),
    path('contact/',contact,name='contact'),
    path('product/',product,name='product'),
    path('login/',login,name='login')
    
]
