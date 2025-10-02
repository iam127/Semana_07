from django.contrib import admin
from django.urls import path, include
from quizzes.views import index_page

urlpatterns = [
    path('admin/', admin.site.urls),

    # Rutas API
    path('api/v1/', include('quizzes.urls')),

    # Página principal
    path('', index_page, name='home'),
]
