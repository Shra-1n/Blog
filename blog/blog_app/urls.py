from django.urls import path
from .views import Home,About,Posts,Contact

urlpatterns = [
    path('',Home, name = 'index'),
    path('about/',About, name = 'about'),
    path('posts/',Posts, name = 'posts'),
    path('contact/',Contact, name = 'contact'),
]