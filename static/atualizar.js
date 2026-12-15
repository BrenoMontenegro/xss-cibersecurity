// Estado que o servidor tinha quando esta pagina foi aberta
let estadoInicial = null;

// Pergunta ao servidor o estado atual e recarrega a pagina se algo mudou
async function verificarEstado() {
    const resposta = await fetch("/estado", { cache: "no-store" });
    const estadoAtual = await resposta.json();

    // Primeira consulta: apenas guarda o estado
    if (estadoInicial === null) {
        estadoInicial = estadoAtual;
        return;
    }

    // O modo (vulneravel ou seguro) mudou em qualquer navegador
    const modoMudou = estadoAtual.modo_seguro !== estadoInicial.modo_seguro;

    // Um comentario novo foi postado (so importa na pagina de comentarios)
    const estaNaPaginaDeComentarios = location.pathname === "/comentarios";
    const comentariosMudaram =
        estadoAtual.total_de_comentarios !== estadoInicial.total_de_comentarios;

    if (modoMudou || (estaNaPaginaDeComentarios && comentariosMudaram)) {
        location.reload();
    }
}

// Repete a consulta a cada 1,5 segundo (erros de rede sao ignorados)
setInterval(() => verificarEstado().catch(() => {}), 1500);
verificarEstado().catch(() => {});
