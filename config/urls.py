from django.contrib import admin
from django.urls import path
from siteapp import views
urlpatterns=[path('admin/',admin.site.urls),path('',views.home,name='home'),path('services/',views.services,name='services'),path('services/<slug:slug>/',views.service,name='service'),path('areas/',views.areas,name='areas'),path('areas/<slug:slug>/',views.area,name='area'),path('about/',views.about,name='about'),path('gallery/',views.gallery,name='gallery'),path('contact/',views.contact,name='contact'),path('blog/',views.blog,name='blog'),path('blog/<slug:slug>/',views.post,name='post'),path('privacy/',views.privacy,name='privacy'),path('robots.txt',views.robots),path('sitemap.xml',views.sitemap),path('health/',views.health)]
