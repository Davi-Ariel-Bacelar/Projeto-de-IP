<h1 align="center">🎄 Byte: O Resgate do Papai Noel</h1>

<h2 align="center">Projeto de Introdução à Programação - S.I. (2026.2)</h2>

## 1. Sobre o projeto

**Byte: O Resgate do Papai Noel** é um jogo 2D em Python, feito em grupo para a cadeira de **Introdução à Programação** (CIn – UFPE).

A ideia foi juntar tudo o que a disciplina nos ensinou (condicionais, laços, listas e, principalmente, orientação a objetos) num jogo de verdade, com cara de Natal e um pouquinho de estimulação cognitiva, neural e tensão. O jogo cumpre, não só o que o projeto pedia, mas promove, também, a interação inteligente entre máquina e usuário, um "up" que faz da nossa proposta ser diferente, que pode ser resumido em: um personagem controlado pelo jogador, vários tipos de itens para coletar, um registro de quantos itens de cada tipo foram coletados (sempre visível na tela) e um código organizado em classes.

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

Numa oficina escondida sob o gelo, as engrenagens que mantêm o Natal funcionando travaram de repente. As luzes se apagaram e o Papai Noel ficou preso numa sala selada, bem no meio de um labirinto. Quem pode ajudar? O **Byte**, um cachorrinho de gorro e cachecol de Natal.

Seu objetivo é atravessar os labirintos **no escuro**, pegar a chave e chegar até o Papai Noel antes que o **tempo** acabe.

- Chegou até o Papai Noel? **Vitória!** 🎅
- O tempo zerou? **Game over.** Mas dá para tentar de novo.

## 4. Itens e coletáveis

| Item | Quantos | O que faz |
|---|---|---|
| 💡 **Pisca-pisca** | 4 | Acende o labirinto inteiro por 4 segundos |
| ⏱️ **Relógio** | 4 | Dá +10 segundos no tempo |
| 🔑 **Chave** | 1 | Abre o caminho até o Papai Noel |
| 🎅 **Papai Noel** | 1 | É o objetivo: ao encontrá-lo, você vence |

No topo da tela, um painel mostra o tempo que resta e quantos itens de cada tipo você já pegou (por exemplo, `2/4`).

## 5. Tecnologias e bibliotecas

Escolhemos poucas ferramentas, todas simples e adequadas para um projeto de disciplina:

- **Python 3** (versão 3.9): é a linguagem da disciplina, e a sintaxe clara deixou o código fácil de ler e de dividir entre o grupo.
- **pygame 2.6.1**: é uma biblioteca feita para jogos 2D. Ela já traz janela, desenho de imagens, leitura do teclado, retângulos para colisão (`Rect`), controle de FPS e áudio (`pygame.mixer`). Com isso, pudemos focar na lógica do jogo em vez de criar tudo do zero. Para um jogo 2D simples, não precisávamos de um framework maior.
- **VS Code**: editor com terminal integrado e suporte a Git, tudo no mesmo lugar.
- **Git e GitHub**: guardam o histórico do projeto, deixam cada pessoa mexer em arquivos diferentes sem sobrescrever o trabalho dos outros e servem de backup.
- **Pixel art**: estilo que combina com jogo 2D e que dá para fazer com poucos pixels (os sprites têm de 16 a 24 px), com personagem, itens, telas e texturas feitos especialmente para o jogo.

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

- **Contagem regressiva:** são 45 segundos para resgatar o Papai Noel. Os relógios espalhados pelo mapa ajudam a ganhar tempo.
- **Escuridão:** o jogo começa todo apagado. Só dá para enxergar um pequeno círculo de luz em volta do Byte. Os pisca-piscas iluminam tudo por alguns instantes.
- **Chave:** ao pegá-la, uma parte do labirinto se abre e o caminho até o Papai Noel fica livre.
- **Colisões:** o Byte não atravessa as paredes. Dá para esbarrar e perder segundos preciosos!
- **Câmera:** ela segue o Byte pelo mapa, com um zoom que deixa tudo mais perto e mais tenso.
- **Telas:** inicial, como jogar, vitória e game over, todas com visual natalino.
- **Som:** música de fundo no labirinto e um "ho ho ho" quando o Papai Noel é resgatado.

---

## 7. Arquitetura do projeto
Dividimos o código por assunto: cada arquivo cuida de uma parte do jogo. Assim, cada pessoa do grupo podia mexer no seu pedaço sem atrapalhar o trabalho dos outros.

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

1. O `main.py` abre a janela, carrega as imagens, monta o cenário uma única vez (chão e paredes) e cria o Byte, os coletáveis e o HUD.
2. Em seguida, entra no **laço principal**, que roda 60 vezes por segundo: lê o teclado, atualiza o tempo, o movimento e as coletas e desenha tudo.
3. Uma variável `estado` (inicial, história, jogando, vitória ou morte) decide o que aparece na tela.
4. O desenho é feito em **camadas**, de baixo para cima: cenário, itens, Byte, câmera com zoom, escuridão e, por último, o HUD.
5. O mapa grande é desenhado numa superfície à parte. A câmera recorta um pedaço dela, centrado no Byte, e amplia na tela.

**Orientação a objetos:** o Byte (`Jogador`), cada item do mapa (`Coletavel`) e o painel de informações (`HUD`) são objetos de classes próprias, com seus dados e comportamentos guardados dentro delas. O que não pertence a um objeto específico, como criar as paredes e a escuridão, ficou em funções.
Feito com carinho (e bastante frio) por um grupo de estudantes. Boa sorte no escuro! 🐶🎁

**Divisão dos Trabalhos**

**Frente do projeto**                          **Responsáveis**
Laços principal e estados do jogo (main.py) - Davi Ariel e Caio Leonardo
O Byte: movimento e colisão (jogador.py) - Mariana Vitória e Silvio Oliveira
Itens coletáveis (coletaveis.py) - Caio Leonardo e Silvio Oliveira
Labirinto e escuridão (labirinto.py, escuridao.py) - Luis Filipe e Matheus Alves
HUD e configurações (hud.py, configuracoes.py) - Matheus Alves e Mariana Vitória
Arte, telas, sons e README (assets/) - Davi Ariel e Luis Filipe 

**Desafios e erros enfrentados**

**Maior erro**                  **Maior desafio**                      **Lições aprendidas**
Como lidaram com ele?           O maior desafio foi lidar com          O que o grupo leva do projeto?
O maior erro foi?               uma biblioteca nova (Pygame).          1. ideia boa é ideia aplicável;
                                Lidamos utilizando, principal-         2. Organização, disciplina e trabalho em equipe é a chave
                                mente, a documentação que está            para o sucesso;
                                disponível no site oficial do          3. Está aberto a novos aprendizados é essencial para o
                                Python.                                amadurecimento intelectual e profissional.
