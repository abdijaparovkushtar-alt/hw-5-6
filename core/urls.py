from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from apps.base.views import home # Импортируем созданную функцию из views.py

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'), # Добавляем маршрут для главной страницы
]

# Код ниже нужен, чтобы Django мог находить медиафайлы (картинки из моделей)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)