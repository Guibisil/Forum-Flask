const btn_cadastro = document.getElementById('btn_cadastro');

btn_cadastro.addEventListener('click', function(e) {
    e.preventDefault();

    window.location.href='http://127.0.0.1:5000/cadastro'
})
