from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from services import views as services_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', services_views.home, name='home'),  # Home page
    path('accounts/', include('accounts.urls')),  # Include accounts URLs
    path('services/', include('services.urls')),  # Include services URLs
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
