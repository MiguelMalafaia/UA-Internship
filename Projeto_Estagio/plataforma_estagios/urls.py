from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from django.views.generic.base import RedirectView
from vagas.views import lista_vagas, detalhe_vaga, sobre_nos, signup_view, signup_user, signup_empresa, lista_vagas_testes, perfil_utilizador, criar_vaga, remover_vaga, toggle_favorito, editar_vaga, gestao_dashboard, gestao_aprovar, gestao_rejeitar, gestao_restaurar, gestao_eliminar, gestao_remover_utilizador, gestao_remover_vaga
from vagas.forms import CustomPasswordChangeForm

urlpatterns = [
    path('admin/', admin.site.urls),

    path('accounts/login/', auth_views.LoginView.as_view(
        template_name='registration/login.html',
        redirect_authenticated_user=True
    ), name='login'), 
    
    path('', RedirectView.as_view(url='/vagas-lista/'), name='index'), 
    
    path('vagas-lista/', lista_vagas, name='home'),
    path('vaga/<slug:slug>/', detalhe_vaga, name='detalhe_vaga'),
    path('sobre/', sobre_nos, name='sobre'),
    
    path('signup/', signup_view, name='signup'),
    path('signup/candidato/', signup_user, name='signup_user'),
    path('signup/empresa/', signup_empresa, name='signup_empresa'),

    path('vagas/nova/', criar_vaga, name='criar_vaga'),
    
    path('testes/', lista_vagas_testes, name='testes'),

    path('perfil/', perfil_utilizador, name='perfil'),

    path('accounts/password_change/', auth_views.PasswordChangeView.as_view(
        template_name='utilizador/alterar_password.html',
        success_url='/accounts/password_change/done/',
        form_class=CustomPasswordChangeForm
    ), name='password_change'),

    path('accounts/password_change/done/', auth_views.PasswordChangeDoneView.as_view(
        template_name='utilizador/password_alterada.html'
    ), name='password_change_done'),

    path('vagas/remover/<slug:slug>/', remover_vaga, name='remover_vaga'),
    path('vagas/favorito/<slug:slug>/', toggle_favorito, name='toggle_favorito'),
    path('vagas/editar/<slug:slug>/', editar_vaga, name='editar_vaga'),

    path('gestao/', gestao_dashboard, name='gestao_dashboard'),
    path('gestao/aprovar/<int:pk>/', gestao_aprovar, name='gestao_aprovar'),
    path('gestao/rejeitar/<int:pk>/', gestao_rejeitar, name='gestao_rejeitar'),
    path('gestao/restaurar/<int:pk>/', gestao_restaurar, name='gestao_restaurar'),
    path('gestao/eliminar/<int:pk>/', gestao_eliminar, name='gestao_eliminar'),
    path('gestao/remover-utilizador/<int:pk>/', gestao_remover_utilizador, name='gestao_remover_utilizador'),

    path('accounts/password_reset/', auth_views.PasswordResetView.as_view(
        template_name='registration/password_reset/password_reset_form.html',
        email_template_name='registration/password_reset/password_reset_email.txt',
    ), name='password_reset'),

    path('accounts/password_reset/done/', auth_views.PasswordResetDoneView.as_view(
        template_name='registration/password_reset/password_reset_done.html',
    ), name='password_reset_done'),

    path('accounts/reset/done/', auth_views.PasswordResetCompleteView.as_view(
        template_name='registration/password_reset/password_reset_complete.html',
    ), name='password_reset_complete'),

    path('accounts/reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(
        template_name='registration/password_reset/password_reset_confirm.html',
        success_url='/accounts/reset/done/',
    ), name='password_reset_confirm'),

    path('gestao/remover-vaga/<slug:slug>/', gestao_remover_vaga, name='gestao_remover_vaga'),

    path('accounts/', include('django.contrib.auth.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)