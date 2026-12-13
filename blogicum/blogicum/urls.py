from django.conf import settings
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.static import serve

from blog.views import RegistrationView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('auth/registration/', RegistrationView.as_view(),
         name='registration'),
    path('auth/', include('django.contrib.auth.urls')),
    path('pages/', include('pages.urls', namespace='pages')),
    path('', include('blog.urls', namespace='blog')),
]

# Раздача загруженных пользователями изображений при локальном запуске.
urlpatterns += [
    re_path(
        r'^media/(?P<path>.*)$',
        serve,
        {'document_root': settings.MEDIA_ROOT},
    ),
]

handler404 = 'pages.views.page_not_found'

handler500 = 'pages.views.server_error'
