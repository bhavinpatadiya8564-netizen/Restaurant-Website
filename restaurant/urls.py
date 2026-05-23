# restaurant/urls.py

from django.urls import path

from . import views

urlpatterns = [

    path('', views.home,
    name='home'),

    path('about/',
    views.about,
    name='about'),

    path('payment/',
    views.payment,
    name='payment'),

    path('success/',
    views.success,
    name='success'),

]