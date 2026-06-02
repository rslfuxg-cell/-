
from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static
from app.views import mainpage, news_detail   

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', mainpage, name='mainpage'),
    path('news/<int:news_id>/', news_detail, name='news_detail'),
    path('app/', include('app.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
