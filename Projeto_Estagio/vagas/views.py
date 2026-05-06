from django.shortcuts import render, redirect, get_object_or_404
from .models import Vaga, PedidoRegistoEmpresa, VagaFavorita, CustomUser
from django.contrib import messages
from .forms import CandidatoSignUpForm, VagaForm
from django.contrib.auth.decorators import login_required
import re # Função para verificar se os dados introduzidos estão de acordo com o formato correto (regex) 
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.utils import timezone


@login_required
def lista_vagas(request):
    # Começamos com todas as vagas
    vagas = Vaga.objects.all().order_by('-data_publicacao')

    # IMPORTANTE: Captura LISTAS em vez de valores únicos para as checkboxes
    search = request.GET.get('search', '')
    tipos_selecionados = request.GET.getlist('tipo')   # Captura todos os 'tipo' selecionados
    regimes_selecionados = request.GET.getlist('regime') # Captura todos os 'regime' selecionados

    # 1. Filtro de Texto
    if search:
        vagas = vagas.filter(titulo__icontains=search) | vagas.filter(empresa__icontains=search)

    # 2. Filtro de Tipo (Usamos __in para listas)
    if tipos_selecionados:
        vagas = vagas.filter(tipo__in=tipos_selecionados)

    # 3. Filtro de Regime (Usamos __in para listas)
    if regimes_selecionados:
        vagas = vagas.filter(regime__in=regimes_selecionados)

    return render(request, 'vagas/lista.html', {
        'vagas': vagas,
        # Opcional: podes passar as listas explicitamente se o request.GET falhar no HTML
        'tipos_selecionados': tipos_selecionados,
        'regimes_selecionados': regimes_selecionados,
    })

@login_required
def detalhe_vaga(request, slug):
    vaga = get_object_or_404(Vaga, slug=slug)
    favoritos = []
    if request.user.tipo != 'empresa':
        favoritos = Vaga.objects.filter(vagafavorita__utilizador=request.user)
    return render(request, 'vagas/detalhe.html', {'vaga': vaga, 'favoritos': favoritos})


def sobre_nos(request):
    # Renderiza a página sobre o curso
    return render(request, 'vagas/sobre.html')

# 1. Página de escolha (os dois botões)
def signup_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    return render(request, 'registration/signup.html')

# 2. Registo de Candidato
def signup_user(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = CandidatoSignUpForm(request.POST) # Usa o form personalizado
        if form.is_valid():
            user = form.save()
            # Opcional: podes definir o email aqui também se quiseres garantir
            user.email = form.cleaned_data.get('email')
            user.save()
            messages.success(request, f"Conta UA criada para {user.username}!")
            return redirect('login')
    else:
        form = CandidatoSignUpForm()
    return render(request, 'registration/signup/user.html', {'form': form})

def signup_empresa(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        nome = request.POST.get('nome','').strip()
        nif = request.POST.get('nif','').strip()
        email = request.POST.get('email','').strip()
        certidao = request.POST.get('certidao','').strip()

        # --- VALIDAÇÕES ---
        erros = {}

        # Validar o nome (apenas ver se está preenchido)
        if not nome:
            erros['nome'] = "Este campo é obrigatório."
        
        #Validar NIF (tem de ter exatamente 9 dígitos e ser apenas números)
        if not nif:
            erros['nif'] = ("Este campo é obrigatório.")
        elif len(nif) != 9 or not nif.isdigit():
            erros['nif'] = ("O NIF deve ter exatamente 9 números.")

        # Validar o email (ver se está preenchido e se é válido)
        if not email:
            erros['email'] = "Este campo é obrigatório."
        else:
            try:
                validate_email(email)
            except ValidationError:
                erros['email'] = "Insira um endereço de email válido (ex: geral@empresa.pt)."

        # 2. Validar Certidão (exemplo: formato 0000-0000-0000 tem 14 caracteres)
        formato_certidao = r'^[0-9]{4}-[0-9]{4}-[0-9]{4}$'
        if not certidao:
            erros['certidao']=("Este campo é obrigatório.")
        elif not re.match(formato_certidao, certidao):
            erros['certidao']=("O formato é inválido. Use apenas números no formato: 0000-0000-0000.")

        #Se houver erros, não grava e mostra mensagens ao utilizador
        if erros:
            return render(request, 'registration/signup/empresa.html', {
                'erros' : erros,
                'dados': request.POST 
            })

        # --- SE ESTIVER TUDO OK, GRAVA ---
        PedidoRegistoEmpresa.objects.create(
            nome_empresa=nome,
            nif=nif,
            email_contacto=email,
            codigo_certidao=certidao
        )

        messages.success(request, "Pedido enviado com sucesso! Aguarde a nossa validação.")
        return redirect('login')

    return render(request, 'registration/signup/empresa.html')


    

@login_required
def lista_vagas_testes(request):
    # A lógica de dados é igual à original
    vagas = Vaga.objects.all().order_by('-data_publicacao')

    search = request.GET.get('search')
    tipo = request.GET.get('tipo')
    regime = request.GET.get('regime')

    if search:
        vagas = vagas.filter(titulo__icontains=search) | vagas.filter(empresa__icontains=search)
    if tipo:
        vagas = vagas.filter(tipo=tipo)
    if regime:
        vagas = vagas.filter(regime=regime)

    # A ÚNICA DIFERENÇA: Aponta para o teu novo ficheiro de testes
    return render(request, 'testes.html', {'vagas': vagas})

@login_required
def perfil_utilizador(request):
    contexto = {}
    if request.user.tipo == 'empresa':
        contexto['vagas'] = Vaga.objects.filter(empresa=request.user.username).order_by('-data_publicacao')
    else:
        contexto['favoritos'] = Vaga.objects.filter(vagafavorita__utilizador=request.user)
    return render(request, 'utilizador/perfil.html', contexto)
    
def save_model(self, request, obj, form, change):
    if not change:
        # Se for criação, podes garantir que é empresa
        if obj.tipo != 'empresa':
            obj.tipo = 'empresa'
        super().save_model(request, obj, form, change)

@login_required
def criar_vaga(request):
    if request.user.tipo != 'empresa':
        messages.error(request, "Não tens permissão para publicar vagas.")
        return redirect('home')
    
    if request.method == 'POST':
        form = VagaForm(request.POST, request.FILES)
        if form.is_valid():
            vaga = form.save(commit=False)
            vaga.empresa = request.user.username
            vaga.save()
            return redirect('home')
    else:
        form = VagaForm()
    
    return render(request, 'vagas/criar_vaga.html', {'form': form})



@login_required
def remover_vaga(request, slug):
    vaga = get_object_or_404(Vaga, slug=slug)
    
    if request.user.tipo != 'empresa':
        messages.error(request, "Não tens permissão para remover vagas.")
        return redirect('home')
    
    if vaga.empresa != request.user.username:
        messages.error(request, "Não podes remover uma vaga que não é tua.")
        return redirect('perfil')
    
    if request.method == 'POST':
        vaga.delete()
        messages.success(request, "Vaga removida com sucesso.")
    
    return redirect('perfil')


@login_required
def toggle_favorito(request, slug):
    vaga = get_object_or_404(Vaga, slug=slug)
    favorito, criado = VagaFavorita.objects.get_or_create(utilizador=request.user, vaga=vaga)
    
    if not criado:
        # Já era favorito, então remove
        favorito.delete()
    
    # Redireciona de volta para a página onde estava
    return redirect(request.META.get('HTTP_REFERER', 'home'))


@login_required
def editar_vaga(request, slug):
    vaga = get_object_or_404(Vaga, slug=slug)

    if request.user.tipo != 'empresa':
        messages.error(request, "Não tens permissão para editar vagas.")
        return redirect('home')

    if vaga.empresa != request.user.username:
        messages.error(request, "Não podes editar uma vaga que não é tua.")
        return redirect('perfil')

    if request.method == 'POST':
        form = VagaForm(request.POST, request.FILES, instance=vaga)
        if form.is_valid():
            form.save()
            messages.success(request, "Vaga atualizada com sucesso.")
            return redirect('detalhe_vaga', slug=vaga.slug)
    else:
        form = VagaForm(instance=vaga)

    return render(request, 'vagas/editar_vaga.html', {'form': form, 'vaga': vaga})


@login_required
def gestao_dashboard(request):
    if not request.user.is_staff:
        messages.error(request, "Não tens permissão para aceder a esta página.")
        return redirect('home')
    
    pendentes = PedidoRegistoEmpresa.objects.filter(estado='pendente').order_by('-data_pedido')
    aprovados = PedidoRegistoEmpresa.objects.filter(estado='aprovado').order_by('-data_decisao')
    rejeitados = PedidoRegistoEmpresa.objects.filter(estado='rejeitado').order_by('-data_decisao')
    utilizadores = CustomUser.objects.all().order_by('-date_joined')
    vagas = Vaga.objects.all().order_by('-data_publicacao')

    return render(request, 'gestao/dashboard.html', {
        'pendentes': pendentes,
        'aprovados': aprovados,
        'rejeitados': rejeitados,
        'utilizadores': utilizadores,
        'vagas': vagas,
    })

@login_required
def gestao_aprovar(request, pk):
    if not request.user.is_staff:
        return redirect('home')
    
    pedido = get_object_or_404(PedidoRegistoEmpresa, pk=pk)
    pedido.estado = 'aprovado'
    pedido.processado = True
    pedido.data_decisao = timezone.now()
    pedido.decidido_por = request.user
    pedido.save()

    # Vai buscar a password que foi guardada pelo signal
    pedido.refresh_from_db()
    if pedido.password_temporaria:
        messages.success(request, 
            f"Empresa {pedido.nome_empresa} aprovada! "
            f"Username: {pedido.nome_empresa.replace(' ', '_').lower()} | "
            f"Password temporária: {pedido.password_temporaria}"
        )
    else:
        messages.warning(request, f"Empresa {pedido.nome_empresa} aprovada, mas a conta já existia.")
    
    return redirect('gestao_dashboard')

@login_required
def gestao_rejeitar(request, pk):
    if not request.user.is_staff:
        return redirect('home')

    pedido = get_object_or_404(PedidoRegistoEmpresa, pk=pk)
    
    if request.method == 'POST':
        razao = request.POST.get('razao', '').strip()
        pedido.estado = 'rejeitado'
        pedido.razao_rejeicao = razao
        pedido.data_decisao = timezone.now()
        pedido.decidido_por = request.user
        pedido.save()
        messages.success(request, f"Pedido de {pedido.nome_empresa} rejeitado.")
    
    return redirect('gestao_dashboard')

@login_required
def gestao_restaurar(request, pk):
    if not request.user.is_staff:
        return redirect('home')

    pedido = get_object_or_404(PedidoRegistoEmpresa, pk=pk)
    pedido.estado = 'pendente'
    pedido.processado = False
    pedido.razao_rejeicao = None
    pedido.data_decisao = None
    pedido.decidido_por = None
    pedido.save()

    messages.success(request, f"Pedido de {pedido.nome_empresa} restaurado.")
    return redirect('gestao_dashboard')

@login_required
def gestao_eliminar(request, pk):
    if not request.user.is_staff:
        return redirect('home')

    pedido = get_object_or_404(PedidoRegistoEmpresa, pk=pk)
    if request.method == 'POST':
        pedido.delete()
        messages.success(request, "Pedido eliminado definitivamente.")
    
    return redirect('gestao_dashboard')

@login_required
def gestao_remover_utilizador(request, pk):
    if not request.user.is_staff:
        return redirect('home')
    
    utilizador = get_object_or_404(CustomUser, pk=pk)
    
    if request.method == 'POST':
        if utilizador == request.user:
            messages.error(request, "Não podes remover a tua própria conta.")
            return redirect('gestao_dashboard')
        utilizador.delete()
        messages.success(request, f"Utilizador {utilizador.username} removido com sucesso.")
    
    return redirect('gestao_dashboard')


@login_required
def gestao_remover_vaga(request, slug):
    if not request.user.is_staff:
        return redirect('home')
    
    vaga = get_object_or_404(Vaga, slug=slug)
    if request.method == 'POST':
        vaga.delete()
        messages.success(request, f"Vaga '{vaga.titulo}' removida com sucesso.")
    
    return redirect('gestao_dashboard')