# 🎄 Byte: O Resgate do Papai Noel

![Tela inicial do jogo](assets/tela_inicial.png)

## 1. Sobre o projeto

**Byte: O Resgate do Papai Noel** é um jogo 2D em Python, feito em grupo para a cadeira de **Introdução à Programação** (CIn – UFPE).

A ideia foi juntar tudo o que a disciplina nos ensinou (condicionais, laços, listas e, principalmente, orientação a objetos) num jogo de verdade, com cara de Natal e um pouquinho de tensão. O jogo cumpre o que o projeto pedia: um personagem controlado pelo jogador, vários tipos de itens para coletar, um registro de quantos itens de cada tipo foram coletados (sempre visível na tela) e um código organizado em classes.

**Feito por:** *Caio Leonardo - Davi Ariel - Mariana Vitória - Matheus Alves - Luís Filipe*

## 2. Descrição e objetivo

Numa oficina escondida sob o gelo, as engrenagens que mantêm o Natal funcionando travaram de repente. As luzes se apagaram e o Papai Noel ficou preso numa sala selada, bem no meio de um labirinto. Quem pode ajudar? O **Byte**, um cachorrinho de gorro e cachecol de Natal.

Seu objetivo é atravessar os labirintos **no escuro**, pegar a chave e chegar até o Papai Noel antes que o **tempo** acabe.

- Chegou até o Papai Noel? **Vitória!** 🎅
- O tempo zerou? **Game over.** Mas dá para tentar de novo.

## 3. Itens e coletáveis

| Item | Quantos | O que faz |
|---|---|---|
| 💡 **Pisca-pisca** | 4 | Acende o labirinto inteiro por 4 segundos |
| ⏱️ **Relógio** | 4 | Dá +10 segundos no tempo |
| 🔑 **Chave** | 1 | Abre o caminho até o Papai Noel |
| 🎅 **Papai Noel** | 1 | É o objetivo: ao encontrá-lo, você vence |

No topo da tela, um painel mostra o tempo que resta e quantos itens de cada tipo você já pegou (por exemplo, `2/4`).

## 4. Tecnologias e bibliotecas

- **Python 3** (usamos a versão 3.9)
- **pygame 2.6.1**: janela, desenho, teclado, colisões, tempo e áudio (`pygame.mixer`)
- **VS Code** para programar e **Git/GitHub** para trabalhar em grupo
- **Arte em pixel art** feita especialmente para o jogo (personagem, itens, telas e texturas)
- Código organizado em classes e módulos: `Jogador`, `Coletavel`, `HUD`, além dos módulos do labirinto e da escuridão

**Como rodar:**

```bash
git clone https://github.com/Davi-Ariel-Bacelar/Projeto-de-IP.git
cd Projeto-de-IP
python3 -m venv .venv
source .venv/bin/activate      # no Windows: .venv\Scripts\activate
pip install pygame
python3 jogo.py
```

## 5. Mecânicas e funcionalidades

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
