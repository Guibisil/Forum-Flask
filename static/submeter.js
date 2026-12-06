const btn_limpar = document.getElementById('btn_limpar');
const titulo = document.getElementById('titulo')
const conteudo = document.getElementById('conteudo')

btn_limpar.addEventListener('click', function(e) {
    e.preventDefault();

    titulo.value = ''
    conteudo.value = ''
})