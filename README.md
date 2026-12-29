# Dom Miolo (mod de Friday Night Funkin', V-Slice)

Mod de fã, tema Pibby, para o V-Slice (0.8.x), pensado para jogar no celular. Música: **Reasoning**. Semana: DOM MIOLO.

**Baixar e jogar:** [`jogo/dom-miolo-v0.6.0.zip`](jogo/dom-miolo-v0.6.0.zip). Abra o jogo uma vez, coloque o zip (sem extrair) na pasta `mods` do jogo, force a parada do app e abra de novo. No Android a pasta aparece no app Arquivos, na lateral, em "Friday Night Funkin'".

Testado no V-Slice 0.8.7 compilado no Linux, no automático (os dois finais, recomeço no meio de um golpe, erros de propósito, tela 16:9 e layout de celular em 20:9). No celular quem testa é o autor.

- `jogo/fonte`: o que transforma arte e música em mod: `chart.py` (as setas), `scripts` (cenas, notas, barra de vida) e `empacota.py` (monta a pasta e o zip).

Setas especiais (são as setas normais, só com um detalhe):

- **Dourada com mira**: atirar. Na esquerda atira o LM, na direita o Chaz, as duas juntas são os dois. Errar só perde o tiro.
- **Vermelha com "!"**: desviar. Para baixo abaixa (pão voando), para cima pula (onda de gosma ou o rolo da Dona Broa). Errar custa uns 25% da barra.
- Cada nota do Miolo drena vida (mais no difícil), 20% a mais nos dois drops, na abertura da batalha final e no trecho com todos. A drenagem sozinha para em 15% da barra: nunca mata.

- `musica/atirou` e `musica/segurou`: Inst, uma faixa por voz e o efeito da escolha, para cada final. Os dois são idênticos até o tiro (1:51,5).
- `musica/mapa.json`: tempo de cada glitch, clarão, tiro e recarga, para a tela acompanhar o som.
- `musica/ouvir`: as músicas prontas em MP3.
- `musica/fonte`: o código que compõe, canta e mixa.
- `arte/previa`: vídeo de 50 s juntando arte e música (com a abertura, em que o LM recarrega a escopeta; é de antes dos curativos e da barra de vida), mais as folhas com todas as poses. **É montagem, não gravação do jogo.**
- `arte/mod`: personagens, cenário, notas, silhuetas e os arquivos de dados no formato do V-Slice.
- `arte/fonte`: o código que desenha tudo. `bash arte/fonte/gera.sh PASTA_TEMP` gera `arte/mod` de novo, igualzinho.

A arte é toda em pixel art: as cabeças do LM, do Chaz, da Rilley e do Urso saem dos sprites do jogo do autor (`arte/fonte/sprites`), e as folhas ficam no tamanho real do pixel (o jogo amplia 8x, com `isPixel`). Só a gosma do glitch usa blocos menores.

Abertura do LM: `idle-arma` (parado com a arma), `abertura-recarrega` (compasso 3, passo 8) e `abertura-guarda` (compasso 6, passo 12). O som da recarga já está no Inst.

170 BPM. Só personagem infectado tem glitch na voz.

Na batalha final entram mais dois infectados originais da padaria: Seu Sonho e Dona Broa. 

**Cena de morte (tem sangue).** Antes da batalha final morre só o LM: é decapitado e a gosma levanta o corpo. Na batalha final cada um morre de um jeito: Rilley espetada, Chaz partido ao meio, Urso mastigado (se o LM não atirou nele) e o LM por último. Tocar na tela ou apertar ENTER pula e tenta de novo a qualquer momento depois do primeiro segundo. Desenhos: `arte/fonte/morte_poses.js` e `morte.py`; som e música: `jogo/fonte/morte_som.py`; roteiro e câmera: `jogo/fonte/scripts/modules/miolo-morte.hxc`.

**Capa no Freeplay.** Rilley, LM e Chaz de frente, numa vinheta redonda, com a gosma tomando a padaria em volta. A gosma se mexe: o jogo aceita uma folha animada por cima da capa, então ela abre quando a música é escolhida e fica escorrendo pela borda. Rostos: `arte/fonte/capa/`, feitos pelo LM com IA e passados para o tamanho real do pixel; montagem: `arte/fonte/capa.py`.

**Menu de pausa (modo varredura).** Pausar congela a cena: uma onda sai de quem está em cena, tira a cor de tudo e a câmera mergulha no rosto dele (quase sempre o LM; nas silhuetas e no trecho do Urso, quem estiver lá, sem revelar a silhueta). Continuar é a mesma animação ao contrário, e a música volta no ponto em que parou. Um objetivo só, "Não deixe eles tocarem em você", e a probabilidade de sucesso muda conforme se joga (vida, acertos recentes e gerais, o que falta da música e quanto o Miolo ainda drena), com a diferença desde a última pausa. A conta vem de partidas simuladas com as regras do mod, então é uma estimativa: `jogo/fonte/chance.py`. Desenhos: `arte/fonte/pausa.py`; sons: `jogo/fonte/pausa_som.py`; câmera e toque: `jogo/fonte/scripts/modules/miolo-pausa.hxc`.

**Movimento.** A cada batida a tela inteira entorta para um lado e volta devagar, a câmera é puxada para o lado da seta e os móveis pulam. Quem desliga o zoom da câmera nas opções do jogo recebe só um pouco disso, e quem desliga as luzes piscando recebe clarões bem mais fracos.

A cena das silhuetas tem clarões de tela cheia. Eles estão marcados com `pisca: true` em `arte/mod/data/cenas/silhuetas.json`, para dar para desligar.

Para gerar tudo de novo faltam aqui, de propósito, as gravações grandes de terceiros: o VocalSet (https://zenodo.org/records/1193957) e a voz original do critter (ver `CREDITS.md`).

**Leia o `CREDITS.md`: a voz do LM não é nossa.**
