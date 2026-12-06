from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.forms import UserCreationForm
from .models import Produto
from .forms import MensagemContatoForm, ProdutoForm

def home(request):
    produtos = Produto.objects.filter(ativo=True,destaque=True )
    return render(request, 'core/home.html', {'produtos': produtos})

def produtos(request):
    lista_produtos = Produto.objects.filter(ativo=True).order_by('nome')
    busca = request.GET.get('busca', '').strip()
    if busca:
        lista_produtos = lista_produtos.filter(nome__icontains=busca)

    return render(request, 'core/produtos.html', {'produtos': lista_produtos,'busca': busca})

def produto(request, id):
    produto = get_object_or_404(Produto,id=id,ativo=True)

    return render(request, 'core/produto.html', {'produto': produto})

def carrinho(request):
    return render(request, 'core/carrinho.html')

def login_usuario(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        usuario = authenticate(request,username=username,password=password)

        if usuario is not None:
            login(request, usuario)
            messages.success(request,'Bem-vinda ao BellaStyle!')
            return redirect('home')

        messages.error(request,'Usuário ou senha incorretos.')

    return render(request, 'core/login.html')

def cadastro(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'Cadastro realizado com sucesso!')
            return redirect('login')

        messages.error(request,'Verifique os dados informados.')

    else:
        form = UserCreationForm()

    return render(request, 'core/cadastro.html', {'form': form})

@login_required(login_url='login')
def conta(request):
    return render(request, 'core/conta.html', {'usuario': request.user})

def contato(request):
    if request.method == 'POST':
        form = MensagemContatoForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request,'Sua mensagem foi enviada com sucesso!')
            return redirect('contato')

        messages.error(request,'Não foi possível enviar. Verifique os campos.')

    else:
        form = MensagemContatoForm()

    return render(request, 'core/contato.html', {'form': form})

def logout_usuario(request):
    if request.method == 'POST':
        logout(request)
        messages.success(
            request,
            'Você saiu da sua conta.'
        )
        return redirect('home')

    return redirect('home')

def cadastrar_produto(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('listar_produtos')

    else:
        form = ProdutoForm()

    return render(request, 'core/produto_form.html', {
        'form': form
    })

def listar_produtos(request):
    produtos = Produto.objects.all()

    return render(request, 'core/listar_produtos.html', {
        'produtos': produtos
    })

def editar_produto(request, id):
    produto = get_object_or_404(Produto, id=id)

    if request.method == 'POST':
        form = ProdutoForm(
            request.POST,
            request.FILES,
            instance=produto
        )

        if form.is_valid():
            form.save()
            return redirect('listar_produtos')

    else:
        form = ProdutoForm(instance=produto)

    return render(request, 'core/produto_form.html', {
        'form': form
    })

def excluir_produto(request, id):
    produto = get_object_or_404(Produto, id=id)

    if request.method == 'POST':
        produto.delete()
        return redirect('listar_produtos')

    return render(request, 'core/confirmar_exclusao.html', {
        'produto': produto
    })

def administrador(user):
    return user.is_authenticated and user.is_staff


@user_passes_test(administrador, login_url='login')
def admin_produtos(request):
    lista_produtos = Produto.objects.all().order_by('nome')

    return render(request, 'core/admin_produtos.html', {
        'produtos': lista_produtos
    })


@user_passes_test(administrador, login_url='login')
def admin_produto_criar(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            messages.success(request, 'Produto cadastrado com sucesso!')
            return redirect('admin_produtos')

    else:
        form = ProdutoForm()

    return render(request, 'core/admin_produto_form.html', {
        'form': form,
        'titulo': 'Cadastrar produto'
    })


@user_passes_test(administrador, login_url='login')
def admin_produto_editar(request, id):
    produto = get_object_or_404(Produto, id=id)

    if request.method == 'POST':
        form = ProdutoForm(
            request.POST,
            request.FILES,
            instance=produto
        )

        if form.is_valid():
            form.save()
            messages.success(request, 'Produto atualizado com sucesso!')
            return redirect('admin_produtos')

    else:
        form = ProdutoForm(instance=produto)

    return render(request, 'core/admin_produto_form.html', {
        'form': form,
        'titulo': 'Editar produto'
    })

@user_passes_test(administrador, login_url='login')
def admin_produto_excluir(request, id):
    produto = get_object_or_404(Produto, id=id)

    if request.method == 'POST':
        produto.delete()
        messages.success(request, 'Produto excluído com sucesso!')
        return redirect('admin_produtos')

    return render(request, 'core/admin_produto_excluir.html', {
        'produto': produto
    })
