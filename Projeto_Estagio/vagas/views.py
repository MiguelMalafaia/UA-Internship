from django.shortcuts import render, get_object_or_404
from .models import Vaga
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from .forms import CandidatoSignUpForm
from .models import PedidoRegistoEmpresa
from django.contrib.auth.decorators import login_required

@login_required
def lista_vagas(request):
    # Começamos com todas as vagas ordenadas pela data mais recente
    vagas = Vaga.objects.all().order_by('-data_publicacao')

    # Captura dos parâmetros da URL (enviados pelo formulário GET)
    search = request.GET.get('search')
    tipo = request.GET.get('tipo')
    regime = request.GET.get('regime')

    # 1. Filtro de Texto (Pesquisa por título ou empresa)
    if search:
        vagas = vagas.filter(titulo__icontains=search) | vagas.filter(empresa__icontains=search)

    # 2. Filtro de Tipo (curricular, verao, profissional)
    if tipo:
        vagas = vagas.filter(tipo=tipo)

    # 3. Filtro de Regime (presencial, hibrido, remoto)
    if regime:
        vagas = vagas.filter(regime=regime)

    return render(request, 'vagas/lista.html', {'vagas': vagas})

@login_required
def detalhe_vaga(request, slug):
    # Procura a vaga pelo ID ou retorna erro 404 se não existir
    vaga = get_object_or_404(Vaga, slug=slug)
    return render(request, 'vagas/detalhe.html', {'vaga': vaga})

@login_required 
def sobre_nos(request):
    # Renderiza a página sobre o curso
    return render(request, 'vagas/sobre.html')

# 1. Página de escolha (os dois botões)
def signup_view(request):
    return render(request, 'registration/signup.html')

# 2. Registo de Candidato
def signup_user(request):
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
    if request.method == 'POST':
        nome = request.POST.get('nome')
        nif = request.POST.get('nif')
        email = request.POST.get('email')
        certidao = request.POST.get('certidao')

        # --- VALIDAÇÕES ---
        erros = []

        # 1. Validar NIF (tem de ter exatamente 9 dígitos e ser apenas números)
        if not nif or len(nif) != 9 or not nif.isdigit():
            erros.append("O NIF deve ter exatamente 9 números.")

        # 2. Validar Certidão (exemplo: formato 0000-0000-0000 tem 14 caracteres)
        # Se quiseres apenas validar que não é muito curto:
        if not certidao or len(certidao) < 12:
            erros.append("O Código de Certidão Permanente é inválido ou demasiado curto.")

        # Se houver erros, não grava e mostra mensagens ao utilizador
        if erros:
            for erro in erros:
                messages.error(request, erro)
            # Mantém os dados no formulário para o utilizador corrigir
            return render(request, 'registration/signup/empresa.html', {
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
    return render(request, 'perfil.html')