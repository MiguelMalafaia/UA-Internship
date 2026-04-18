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
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from django.views.generic.base import RedirectView
# Importamos todas as views necessárias da app vagas
from vagas.views import lista_vagas, detalhe_vaga, sobre_nos, signup_view, signup_user, signup_empresa, lista_vagas_testes, perfil_utilizador, criar_vaga, remover_vaga, toggle_favorito, editar_vaga, gestao_dashboard, gestao_aprovar, gestao_rejeitar, gestao_restaurar, gestao_eliminar, gestao_remover_utilizador


urlpatterns = [
    path('admin/', admin.site.urls),

    path('accounts/login/', auth_views.LoginView.as_view(
        template_name='registration/login.html',
        redirect_authenticated_user=True  # ISTO resolve o teu problema
    ), name='login'), 
    
    # Esta linha faz com que ao abrir o site, ele vá direto para /login/
    path('', RedirectView.as_view(url='/vagas-lista/'), name='index'), 
    
    path('vagas-lista/', lista_vagas, name='home'), # Mudamos o nome da URL da lista
    path('vaga/<slug:slug>/', detalhe_vaga, name='detalhe_vaga'),
    path('sobre/', sobre_nos, name='sobre'),
    
    path('signup/', signup_view, name='signup'),
    path('signup/candidato/', signup_user, name='signup_user'),
    path('signup/empresa/', signup_empresa, name='signup_empresa'),

    # No seu urls.py da app vagas
    path('vagas/nova/', criar_vaga, name='criar_vaga'),
    
    path('testes/', lista_vagas_testes, name='testes'),

    path('perfil/', perfil_utilizador, name='perfil'),

    path('accounts/password_change/', auth_views.PasswordChangeView.as_view(
        template_name='utilizador/alterar_password.html',
        success_url='/accounts/password_change/done/'
    ), name='password_change'),

    path('accounts/password_change/done/', auth_views.PasswordChangeDoneView.as_view(
        template_name='utilizador/password_alterada.html'
    ), name='password_change_done'),
 

    path('accounts/', include('django.contrib.auth.urls')),

    path('vagas/remover/<slug:slug>/', remover_vaga, name='remover_vaga'),

    path('vagas/favorito/<slug:slug>/', toggle_favorito, name='toggle_favorito'),

    path('vagas/editar/<slug:slug>/', editar_vaga, name='editar_vaga'),

    #Urls para o controlo da STAFF
    path('gestao/', gestao_dashboard, name='gestao_dashboard'),
    path('gestao/aprovar/<int:pk>/', gestao_aprovar, name='gestao_aprovar'),
    path('gestao/rejeitar/<int:pk>/', gestao_rejeitar, name='gestao_rejeitar'),
    path('gestao/restaurar/<int:pk>/', gestao_restaurar, name='gestao_restaurar'),
    path('gestao/eliminar/<int:pk>/', gestao_eliminar, name='gestao_eliminar'),
    path('gestao/remover-utilizador/<int:pk>/', gestao_remover_utilizador, name='gestao_remover_utilizador'),
    
]

# Servir ficheiros media durante o desenvolvimento
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
