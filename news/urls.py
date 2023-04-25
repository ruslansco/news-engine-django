
from . import views
from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.project_home, name='project-home'),
    
    #path('article/', views.view_article, name='view-article'),
    #path('admin/', admin.site.urls),
    #path('hello/', views.hello_world),
    #path('sources/', views.sources),
    #path('articles/', views.articles),
  
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
