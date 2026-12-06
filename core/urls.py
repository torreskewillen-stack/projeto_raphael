
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('produtos/', views.produtos, name='produtos'),
    path('produto/<int:id>', views.produto, name='produto'),
    path('carrinho/', views.carrinho, name='carrinho'),
    path('login/', views.login_usuario, name='login'),
    path('cadastro/', views.cadastro, name='cadastro'),
    path('conta/', views.conta, name='conta'),
    path('contato/', views.contato, name='contato'),
    path('logout/', views.logout_usuario, name='logout'),

    # Área administrativa de produtos
    path(
        'administracao/produtos/',
        views.admin_produtos,
        name='admin_produtos'
    ),

    path(
        'administracao/produtos/novo/',
        views.admin_produto_criar,
        name='admin_produto_criar'
    ),

    path(
        'administracao/produtos/editar/<int:id>/',
        views.admin_produto_editar,
        name='admin_produto_editar'
    ),

    path(
        'administracao/produtos/excluir/<int:id>/',
        views.admin_produto_excluir,
        name='admin_produto_excluir'
    ),
]
