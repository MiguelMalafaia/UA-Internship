from django.contrib import admin
from .models import Vaga, PedidoRegistoEmpresa, CustomUser

admin.site.register(Vaga)

@admin.register(PedidoRegistoEmpresa)
class PedidoRegistoEmpresaAdmin(admin.ModelAdmin):
    # Juntei todas as colunas úteis aqui
    list_display = ('nome_empresa', 'nif', 'email_contacto', 'data_pedido', 'processado')
    
    # Filtros para ajudar a encontrar pedidos pendentes
    list_filter = ('processado', 'data_pedido')
    
    # Pesquisa por nome ou NIF
    search_fields = ('nome_empresa', 'nif')
    
    # O "pulo do gato": permite aprovar (mudar para True) sem abrir o registo
    list_editable = ('processado',)

@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'tipo', 'is_active')
    list_filter = ('tipo', 'is_active')
    search_fields = ('username', 'email')
    list_editable = ('is_active',)