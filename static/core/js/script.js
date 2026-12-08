
function obterCarrinho() {
    return JSON.parse(localStorage.getItem('carrinho')) || [];
}

function salvarCarrinho(carrinho) {
    localStorage.setItem('carrinho', JSON.stringify(carrinho));
}

function formatarPreco(valor) {
    return Number(valor).toLocaleString('pt-BR', {
        style: 'currency',
        currency: 'BRL'
    });
}

// Adicionar produto à sacola
function adicionarCarrinho(nome, preco) {
    let carrinho = obterCarrinho();

    const quantidade = parseInt(
        document.getElementById('quantidade')?.value || 1
    );

    if (quantidade < 1 || isNaN(quantidade)) {
        alert('Informe uma quantidade válida.');
        return;
    }

    const produtoExistente = carrinho.find(
        produto => produto.nome === nome
    );

    if (produtoExistente) {
        produtoExistente.quantidade += quantidade;
    } else {
        carrinho.push({
            nome: nome,
            preco: Number(preco),
            quantidade: quantidade
        });
    }

    salvarCarrinho(carrinho);

    alert('Produto adicionado à sacola!');
}

// Exibir produtos na página do carrinho
function renderizarCarrinho() {
    const container = document.getElementById('itens-carrinho');

    // Se não estiver na página do carrinho, não faz nada
    if (!container) return;

    const carrinho = obterCarrinho();

    container.innerHTML = '';

    if (carrinho.length === 0) {
        container.innerHTML = '<p>Sua sacola está vazia.</p>';
    }

    let subtotal = 0;

    carrinho.forEach((produto, indice) => {
        const totalProduto = Number(produto.preco) * produto.quantidade;
        subtotal += totalProduto;

        const item = document.createElement('div');
        item.className = 'item-carrinho';

        const nome = document.createElement('h3');
        nome.textContent = produto.nome;

        const preco = document.createElement('p');
        preco.textContent = 'Preço: ' + formatarPreco(produto.preco);

        const quantidade = document.createElement('p');
        quantidade.textContent = 'Quantidade: ' + produto.quantidade;

        const total = document.createElement('p');
        total.textContent = 'Subtotal: ' + formatarPreco(totalProduto);

        const remover = document.createElement('button');
        remover.textContent = 'Remover';
        remover.className = 'botao';
        remover.type = 'button';

        remover.addEventListener('click', function () {
            removerProduto(indice);
        });

        item.append(nome, preco, quantidade, total, remover);
        container.appendChild(item);
    });

    document.getElementById('subtotal').textContent =
        formatarPreco(subtotal);

    document.getElementById('total').textContent =
        formatarPreco(subtotal);
}

// Remover produto
function removerProduto(indice) {
    const carrinho = obterCarrinho();

    carrinho.splice(indice, 1);

    salvarCarrinho(carrinho);
    renderizarCarrinho();
}

// Atualizar o carrinho ao abrir a página
document.addEventListener('DOMContentLoaded', function () {
    renderizarCarrinho();
});

