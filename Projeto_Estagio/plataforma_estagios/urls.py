"""
URL configuration for plataforma_estagios project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from vagas.views import lista_vagas, detalhe_vaga, sobre_nos
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lista_vagas, name='home'),
    path('vaga/<int:vaga_id>/', detalhe_vaga, name='detalhe_vaga'),
    path('sobre/', sobre_nos, name='sobre'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

from vagas.views import lista_vagas, detalhe_vaga, sobre_nos # Adiciona o import

#Add Django site authentication urls (for login, logout, password management)
urlpatterns += [
    path('accounts/', include('django.contrib.auth.urls')),
]
