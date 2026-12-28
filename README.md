# Dom Miolo (mod de Friday Night Funkin', V-Slice)

Mod de fã, tema Pibby. **Em construção: ainda não foi testado dentro do V-Slice.**

- `musica/atirou` e `musica/segurou`: Inst, uma faixa por voz e o efeito da escolha, para cada final. Os dois são idênticos até o tiro (1:51,5).
- `musica/mapa.json`: tempo de cada glitch, clarão, tiro e recarga, para a tela acompanhar o som.
- `musica/ouvir`: as músicas prontas em MP3.
- `musica/fonte`: o código que compõe, canta e mixa.
- `arte/previa`: vídeo de 36 s juntando arte e música, mais as folhas com todas as poses. **É montagem, não gravação do jogo.**
- `arte/mod`: personagens, cenário, notas, silhuetas e os arquivos de dados no formato do V-Slice.
- `arte/fonte`: o código que desenha tudo.

170 BPM. Só personagem infectado tem glitch na voz.

Falta fazer: o chart (as setas de verdade), os scripts das cenas (vozes roubadas, silhuetas, escolha do tiro), a cena de morte e o empacotamento. As setas da prévia são só demonstração.

A cena das silhuetas tem clarões de tela cheia. Eles estão marcados com `pisca: true` em `arte/mod/data/cenas/silhuetas.json`, para dar para desligar.

Para gerar tudo de novo faltam aqui, de propósito, as gravações grandes de terceiros: o VocalSet (https://zenodo.org/records/1193957) e a voz original do critter (ver `CREDITS.md`).

**Leia o `CREDITS.md`: a voz do LM não é nossa.**
