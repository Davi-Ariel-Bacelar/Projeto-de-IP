# Projeto de Introdução à Programação
### Byte: O Resgate do Papai Noel

Jogo 2D em Python (pygame), feito em grupo para a disciplina de Introdução a Programação.

O Byte precisa atravessar um labirinto às escuras, pegar a chave e abrir a sala final para resgatar o Papai Noel, tudo contra o relógio.

### Objetivo

O Papai Noel está preso numa sala trancada no fim de um labirinto de gelo. O Byte tem que chegar até lá antes que o tempo acabe, pegando a chave pelo caminho.

Vitória: abrir a porta e resgatar o Papai Noel.
Derrota (game over): o tempo chegar a 0.

### História

#### I. O silêncio das engrenagens
Existe uma oficina no extremo do mundo, escondida sob o gelo, onde o tempo nunca foi um
problema. Suas engrenagens douradas giram desde antes de qualquer calendário, e é delas
que depende a noite mais longa do ano.
Até que, numa madrugada, elas pararam.
Primeiro veio um estalo, depois um rangido profundo que atravessou os corredores de gelo.
As luzes se apagaram uma a uma, as portas se fecharam por dentro, e a sala onde o Papai
Noel trabalhava foi selada por trancas que ninguém jamais havia visto. Ninguém sabe ao
certo o que causou a falha. Alguns dizem que uma peça muito antiga se rompeu. Outros
juram ter ouvido, dentro das paredes, uma engrenagem girando sozinha, ao contrário.

#### II. Quem restou
Em toda a oficina, apenas um ainda se movia: Byte. Ninguém se lembra de quando ele
chegou, só de que sempre esteve por perto, atento, quieto, esperando por uma noite como
essa.
Byte não sabe consertar as engrenagens. Mas tem coragem e uma certeza: a sala trancada fica
no fim do labirinto, e todo labirinto, por pior que seja, tem fim.
#### Ou o Papai Noel é resgatado, ou a noite nunca chegará ao amanhecer.

#### III. O labirinto às escuras
Os corredores de gelo, antes iluminados, agora são breu. Byte só enxerga o que está a poucos
passos dele, um pequeno círculo de luz que as paredes cortam sem piedade. Além disso,
nada: nem o caminho, nem o perigo, nem a saída.
O labirinto tem duas câmaras quadradas, ligadas por um corredor estreito. Em cada uma,
anéis de gelo se fecham em volta de um núcleo escondido, e quem entra pela esquerda só
chega à sala trancada, à direita, depois de atravessar as duas.
E há o tempo. Mesmo quebradas, as engrenagens ainda sustentam uma contagem regressiva
que ninguém consegue parar. Quando ela chegar ao fim, a oficina se fechará para sempre,
com o Papai Noel lá dentro.

#### IV. O que o caminho guarda
Ao longo do labirinto, algumas coisas ficaram para trás, como se alguém tivesse deixado
pistas.
O *relógio.* Num beco sem saída, longe do caminho certo, repousa um relógio que parece não
pertencer a este lugar. Quem se desvia até ele perde tempo precioso. Mas, ao tocá-lo, a
contagem recomeça do início. Seria uma armadilha ou uma dádiva? Depende de quem
consegue voltar.
*O pisca-pisca.* Fios de luzes de Natal esquecidos pelo chão ainda guardam um resto de
carga. Ao toque do Byte, eles piscam por dez segundos, em lampejos que revelam o labirinto
e somem, deixando a escuridão voltar entre um clarão e outro. Quem quiser aproveitar
precisa memorizar o que viu.
*A chave.* Em algum canto, uma chave dourada espera. É a única que abre a sala selada. Sem
ela, nada se move.

#### V. A sala trancada
No fim do labirinto, Byte encontra a porta: dourada, pesada, cercada de engrenagens
imóveis. Com a chave, ela cede. Lá dentro, ao lado do trenó, o Papai Noel espera, cansado,
mas vivo. As luzes voltam. As engrenagens, uma a uma, retomam o movimento. A oficina desperta.
#### Mas, enquanto todos celebram, Byte nota algo que ninguém mais vê: no fundo do salão, uma única engrenagem ainda gira no sentido contrário. Teria sido mesmo um defeito?

### Da história ao jogo

![Tabela da História ao jogo](assets/Da_historia_ao_jogo.png)

### O cenário: o labirinto da oficina
O labirinto base tem duas câmaras quadradas com anéis concêntricos, ligadas por um
corredor. O Byte entra pela caverna, à esquerda, e a sala do Papai Noel, trancada, fica na
saída da direita. A chave está no coração da câmara da esquerda. O relógio está num beco
sem saída da câmara da direita, fora do caminho certo.

![Labirinto](assets/Labirinto.png)
