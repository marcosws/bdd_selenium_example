# language: pt

Funcionalidade: Pesquisa no Google
  Como um usuário
  Eu quero poder pesquisar no Google
  Para encontrar informações que preciso

  Cenário: Realizar uma pesquisa simples no Google
    Dado que eu estou na página inicial do Google
    Quando eu pesquiso por "Selenium com Python"
    Então devo ver resultados relacionados à minha pesquisa
