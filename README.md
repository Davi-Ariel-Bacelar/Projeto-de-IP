<h1 align="center">🎄 Byte: O Resgate do Papai Noel</h1>

<h2 align="center">Projeto de Introdução à Programação - S.I. (2026.2)</h2>

## 1. Sobre o projeto

**Byte: O Resgate do Papai Noel** é um jogo 2D em Python, feito em grupo para a cadeira de **Introdução à Programação** (CIn – UFPE).

A proposta do projeto foi aplicar, de forma prática, os principais conteúdos estudados ao longo da disciplina, como estruturas condicionais, laços de repetição, listas e programação orientada a objetos. Para isso, desenvolvemos um jogo com temática natalina, que busca unir os conhecimentos adquiridos em sala de aula a uma experiência interativa e divertida, na qual o jogador precisa utilizar o raciocínio e a atenção para superar os desafios apresentados.

O jogador controla um personagem que deve percorrer o cenário em busca de diferentes tipos de itens. À medida que os itens são encontrados e coletados, o jogo atualiza automaticamente um contador que informa a quantidade de cada tipo de item coletado, mantendo esses dados sempre visíveis na tela. Além disso, o código foi estruturado em classes, utilizando os conceitos de programação orientada a objetos para organizar melhor os elementos e o funcionamento do jogo.

**Feito por:** *Caio Leonardo - Davi Ariel - Luís Filipe - Mariana Vitória - Matheus Alves - Silvio Oliveira*

## 2. Imagens do jogo
<table align="center">
  <tr>
    <td align="center">
      <img src="assets/tela_inicial.png" width="100%">
      <br>
      <b>Tela inicial</b>
    </td>
    <td align="center">
      <img src="assets/tela_historia.png" width="100%">
      <br>
      <b>História do jogo</b>
    </td>
  </tr>
</table>

<table align="center">
  <tr>
    <td align="center">
      <img src="assets/jogando1.png" width="96%">
      <br>
      <b>Jogando</b>
    </td>
    <td align="center">
      <img src="assets/jogando2.png" width="100%">
      <br>
      <b>Jogando</b>
    </td>
  </tr>
</table>

<table align="center">
  <tr>
    <td align="center">
      <img src="assets/labirinto_fechado.png" width="100%">
      <br>
      <b>Labirinto fechado (ainda não pegou a chave)</b>
    </td>
    <td align="center">
      <img src="assets/labirinto_aberto.png" width="94%">
      <br>
      <b>Labirinto aberto (já pegou a chave)</b>
    </td>
  </tr>
</table>

<table align="center">
  <tr>
    <td align="center">
      <img src="assets/labirinto_todo.png" width="100%">
      <br>
      <b>Vista do labirinto completo do jogo</b>
    </td>
  </tr>
</table>

<table align="center">
  <tr>
    <td align="center">
      <img src="assets/tela_vitoria.png" width="100%">
      <br>
      <b>Tela da vitória</b>
    </td>
    <td align="center">
      <img src="assets/tela_game_over.png" width="100%">
      <br>
      <b>Tela Game Over</b>
    </td>
  </tr>
</table>

## 3. Descrição e objetivo

Em uma oficina escondida sob o gelo, as engrenagens responsáveis pelo funcionamento do Natal pararam de funcionar. As luzes se apagaram e o Papai Noel ficou preso em uma sala isolada, localizada no centro de um labirinto. Para resolver essa situação, o personagem Byte, mascote da disciplina e um cachorrinho que usa gorro e cachecol natalinos, precisa entrar em ação!

O objetivo do jogador é controlar Byte pelos labirintos, explorando o cenário no escuro, encontrando a chave necessária para abrir a sala e alcançar o Papai Noel antes que o tempo disponível acabe.

O jogo possui duas condições principais de encerramento:

- Vitória: quando o jogador consegue encontrar a chave e chegar até o Papai Noel dentro do tempo estabelecido.

- Game Over: quando o tempo acaba antes de o objetivo ser concluído. Nesse caso, o jogador pode iniciar uma nova tentativa.

## 4. Itens e coletáveis

| Item | Quantos | O que faz |
|---|---|---|
| 💡 **Pisca-pisca** | 4 | Acende o labirinto inteiro por 4 segundos |
| ⏱️ **Relógio** | 4 | Dá +10 segundos no tempo |
| 🔑 **Chave** | 1 | Abre a sala em que o Papai Noel está preso |
| 🎅 **Papai Noel** | 1 | Após coletar a chave, o jogador deve encontrar o Papai Noel para concluir a missão e vencer o jogo |

No topo da tela, um painel mostra o tempo que resta e quantos itens de cada tipo você já pegou (por exemplo, `2/4`).

## 5. Tecnologias e bibliotecas

Para o desenvolvimento do projeto, foram escolhidas ferramentas acessíveis e adequadas às necessidades da disciplina. Cada uma contribuiu para uma etapa da construção do jogo:

- Python 3 (versão 3.9): linguagem de programação utilizada na disciplina e no desenvolvimento da lógica do jogo, incluindo movimentação, regras e interação com os elementos do cenário

- Pygame 2.6.1: biblioteca utilizada para o desenvolvimento de jogos em 2D. Ela oferece recursos como criação de janelas, exibição de imagens, leitura de comandos do teclado, detecção de colisões por meio de objetos Rect, controle de FPS e reprodução de áudio. Dessa forma, foi possível concentrar o desenvolvimento na lógica e nas funcionalidades do jogo, sem precisar implementar esses recursos do zero.

- Visual Studio Code (VS Code): editor de código utilizado durante o desenvolvimento. Seus recursos, como terminal integrado e suporte ao Git, facilitaram a edição, a organização e a execução do projeto.

- Git e GitHub: ferramentas utilizadas para o controle de versão e o compartilhamento dos arquivos. Elas permitiram acompanhar as alterações realizadas no código, organizar o trabalho em grupo e manter um histórico das diferentes etapas do desenvolvimento.

- Pixel Art: estilo gráfico escolhido para a criação dos elementos visuais do jogo, por combinar com a proposta de um jogo em 2D. Os personagens, itens, cenários, telas e texturas foram desenvolvidos  para o projeto, utilizando sprites com dimensões entre 16 e 24 pixels.

**Como rodar:**

```bash
git clone https://github.com/Davi-Ariel-Bacelar/Projeto-de-IP.git
cd Projeto-de-IP
python3 -m venv .venv
source .venv/bin/activate      # no Windows: .venv\Scripts\activate
pip install pygame
python3 jogo.py
```

## 6. Mecânicas e funcionalidades

**Controles**

| Tecla | O que faz |
|---|---|
| ← ↑ → ↓ | Move o Byte |
| ENTER | Avança nas telas (início → como jogar → jogo) |

**Como o jogo funciona**

O jogo apresenta diferentes mecânicas que tornam a experiência mais dinâmica e desafiadora. Cada recurso possui uma função específica e contribui para o cumprimento do objetivo principal: resgatar o Papai Noel antes que o tempo termine.

- Contagem regressiva: o jogador tem 45 segundos para concluir o objetivo. Durante o percurso, é possível encontrar relógios espalhados pelo mapa, que acrescentam alguns segundos ao tempo disponível.

- Sistema de escuridão: o labirinto começa completamente escuro, permitindo que o jogador enxergue apenas uma pequena área iluminada ao redor do Byte. Para ampliar temporariamente a visibilidade, é necessário coletar os pisca-piscas espalhados pelo cenário.

- Chave: é um item essencial para avançar no jogo. Ao coletá-la, uma parte do labirinto é desbloqueada, permitindo o acesso ao caminho que leva até o Papai Noel.

- Sistema de colisões: impede que o personagem atravesse as paredes do labirinto. Além disso, ao colidir com elas, o jogador perde alguns segundos, tornando a movimentação mais estratégica.

- Câmera: acompanha os movimentos do Byte pelo mapa, utilizando um efeito de zoom que aproxima a visualização do cenário e permite acompanhar melhor o percurso do personagem.

- Telas do jogo: o jogo possui telas de início, instruções, vitória e Game Over, todas com elementos visuais que seguem a temática natalina.

- Áudio: conta com música de fundo durante a exploração do labirinto e um efeito sonoro com a expressão "Ho, ho, ho!" quando o Papai Noel é resgatado.

---

## 7. Arquitetura do projeto

O código foi organizado em diferentes arquivos, cada um responsável por uma parte específica do jogo. Essa divisão facilitou a organização do projeto e permitiu que os integrantes do grupo trabalhassem em diferentes partes do desenvolvimento de forma independente, reduzindo conflitos entre as alterações realizadas.

```
Projeto-de-IP/
├── main.py              # ponto de entrada: laço principal, estados e regras do jogo
├── jogador.py           # classe Jogador (o Byte): movimento, colisão e animação
├── coletaveis.py        # classe Coletavel: pisca-pisca, relógio, chave e Papai Noel
├── labirinto.py         # mapas do labirinto e funções que criam e desenham as paredes
├── escuridao.py         # efeito de escuridão em volta do Byte
├── hud.py               # classe HUD: tempo e contadores no topo da tela
├── configuracoes.py     # constantes do jogo (zoom, tempo de vida, duração da luz...)
├── README.md            # este arquivo
├── .gitignore           # o que o Git deve ignorar (como o ambiente virtual)
└── assets/              # todas as imagens e sons
    ├── byte_sprites.png      # folha do Byte: 4 direções x 3 quadros
    ├── byte.png              # Byte parado, olhando para baixo
    ├── luzes.png             # pisca-pisca (coletável)
    ├── relogio.png           # relógio (coletável)
    ├── chave.png             # chave (coletável)
    ├── papai_noel.png        # Papai Noel (coletável)
    ├── chao.png              # textura do chão de gelo
    ├── parede.png            # 4 tipos de bloco de parede
    ├── tela_inicial.png      # tela inicial
    ├── tela_historia.png     # tela "como jogar"
    ├── tela_vitoria.png      # tela de vitória
    ├── tela_game_over.png    # tela de game over
    ├── musica_labirinto.wav  # música de fundo
    └── jogando1.png, jogando2.png, labirinto_*.png   # imagens ilustrativas do README
```

**Quem usa quem**

```
main.py ──► configuracoes.py   (constantes)
   ├──────► labirinto.py       (mapas e paredes)
   ├──────► jogador.py         (o Byte)
   ├──────► coletaveis.py      (os itens)
   ├──────► escuridao.py       (a escuridão)
   └──────► hud.py             (o painel do topo)
```

O `main.py` é o único que conhece todos os outros. Os demais arquivos são independentes entre si: só dependem do pygame. Isso deixa cada parte simples de entender e de testar sozinha.

**Como as peças se encaixam**

- Inicialização: o arquivo main.py é responsável por abrir a janela do jogo, carregar as imagens, construir o cenário (chão e paredes) e criar os objetos principais, como o Byte, os itens coletáveis e o HUD (painel de informações).

- Laço principal: após a inicialização, o jogo entra em um laço de execução que funciona a 60 quadros por segundo. Nesse processo, são lidos os comandos do teclado e atualizados elementos como o tempo, a movimentação do personagem e a coleta de itens. Em seguida, todos os elementos são desenhados na tela.

- Controle de estados: uma variável chamada estado determina qual tela ou situação do jogo deve ser apresentada. Entre os estados possíveis estão: inicial, história, jogando, vitória e morte (Game Over).

- Organização da renderização: os elementos visuais são desenhados em camadas, seguindo uma ordem específica: primeiro o cenário, depois os itens coletáveis, o Byte, os efeitos de câmera e zoom, a escuridão e, por último, o HUD. Essa organização garante que cada elemento apareça corretamente na tela.

- Sistema de câmera: como o mapa possui dimensões maiores que a janela do jogo, ele é desenhado em uma superfície separada. A câmera seleciona uma parte desse mapa, acompanhando a posição do Byte, e amplia essa área para exibi-la na tela.

- Programação orientada a objetos: os principais elementos do jogo foram organizados em classes próprias. O personagem Byte é representado pela classe Jogador, os itens coletáveis pela classe Coletavel e o painel de informações pela classe HUD. Cada classe reúne os dados e as funcionalidades relacionados ao elemento que representa. Já os recursos que não pertencem diretamente a um objeto específico, como a criação das paredes e do efeito de escuridão, foram implementados por meio de funções.

## 8. Divisão dos Trabalhos

**Frente do projeto**                          
Laços principais e estado do jogo (main.py) - Davi Ariel e Caio Leonardo

O Byte: movimento e colisão (jogador.py) - Mariana Vitória e Silvio Oliveira

Itens coletáveis (coletaveis.py) - Caio Leonardo e Silvio Oliveira

Labirinto e escuridão (labirinto.py, escuridao.py) - Luis Filipe e Matheus Alves

HUD e configurações (hud.py, configuracoes.py) - Matheus Alves e Mariana Vitória

Arte, telas, sons e README (assets/) - Davi Ariel e Luis Filipe


## 9. Desafios e erros enfrentados

**Maior erro**                                        
Demoramos um pouco para chegar ao denominador comum em relação aos coletáveis, estrutura do jogo e enredo da história.

**Maior desafio**
O maior desafio foi lidar com uma biblioteca nova (Pygame). Lidamos utilizando, principalmente, a documentação que está disponível no site oficial do Python.     

**Lições aprendidas** 

1. Os comentários nos commits são muito importantes
2. O código deve ser escrito para outra pessoa, não para quem está escrevendo

O que o grupo leva do projeto?
A comunicação é muito importante para o bom andamento do projeto

<h2 align="center">Feito com carinho (e bastante frio) por um grupo de estudantes. Boa sorte no escuro! 🐶🎁</h2>
