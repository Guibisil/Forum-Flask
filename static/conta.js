const nome = document.getElementById('nome');
const email = document.getElementById('email');
const btn_info = document.getElementById('btn_info');
const btn_muda = document.getElementById('btn_muda');

let edicao = 1
preencher()

async function preencher() {

    try {
        const resposta = await fetch('/conta/dados');

        const dados = await resposta.json();

        nome.value = dados.nome;
        email.value = dados.email;

    } catch (erro) {
        console.error("Erro ao buscar dados do banco:", erro);
    }
}

btn_info.addEventListener('click', function(e) {
    e.preventDefault()

    if (edicao == 1) {
        edicao = 2
        btn_muda.disabled = false
        nome.disabled = false
        email.disabled = false

        btn_info.innerHTML = 'Cancelar edição'
    } else {
        edicao = 1
        btn_muda.disabled = true
        nome.disabled = true
        email.disabled = true

        btn_info.innerHTML = 'Editar Informações'
        preencher()
    }
})