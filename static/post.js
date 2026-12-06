const novo_comentario = document.getElementById("novo_comentario")
const add_com = document.getElementById('add')

let adicionar = 1

add_com.addEventListener('click', function(e) {
    if (adicionar == 1) {
        adicionar = 2
        novo_comentario.hidden = false
        add_com.innerHTML = "Cancelar Comentário"
    } else {
        adicionar = 1
        novo_comentario.hidden = true
        add_com.innerHTML = "Adicionar Comentário"
    }
})