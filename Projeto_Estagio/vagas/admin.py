from django.contrib import admin
from .models import Vaga
from .models import PedidoRegistoEmpresa

admin.site.register(Vaga)

@admin.register(PedidoRegistoEmpresa)
class PedidoRegistoEmpresaAdmin(admin.ModelAdmin):
    # As colunas que vão aparecer na lista principal
    list_display = ('nome_empresa', 'nif', 'email_contacto', 'data_pedido', 'processado')
    
    # Filtros laterais para encontrares rápido o que falta processar
    list_filter = ('processado', 'data_pedido')
    
    # Campo de pesquisa por nome ou NIF
    search_fields = ('nome_empresa', 'nif')
    
    # Permite marcar como processado diretamente na lista
    list_editable = ('processado',)