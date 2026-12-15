const modoSeguro = document.body.dataset.modoSeguro === "true";
const nome = decodeURIComponent(location.hash.substring(1));
const area = document.getElementById("area-saudacao");

if (nome) {
    if (modoSeguro) {
        area.textContent = "Olá, " + nome + "!";
    } else {
        area.innerHTML = "Olá, " + nome + "!";
    }
} else {
    area.textContent = "Olá, visitante! Adicione #seu-nome na URL.";
}