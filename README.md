<h1 align="center">🎄 Byte: O Resgate do Papai Noel</h1>

<h2 align="center">Projeto de Introdução à Programação - S.I. (2026.2)</h2>

## 1. Sobre o projeto

**Byte: O Resgate do Papai Noel** é um jogo 2D em Python, feito em grupo para a cadeira de **Introdução à Programação** (CIn – UFPE).

A ideia foi juntar tudo o que a disciplina nos ensinou (condicionais, laços, listas e, principalmente, orientação a objetos) num jogo de verdade, com cara de Natal e um pouquinho de tensão. O jogo cumpre o que o projeto pedia: um personagem controlado pelo jogador, vários tipos de itens para coletar, um registro de quantos itens de cada tipo foram coletados (sempre visível na tela) e um código organizado em classes.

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

Feito com carinho (e bastante frio) por um grupo de estudantes. Boa sorte no escuro! 🐶🎁
