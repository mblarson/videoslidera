# PULSO • Portal UMADEMATS 2027

[Assistir ou baixar o filme em Full HD](https://raw.githubusercontent.com/mblarson/videoslidera/main/Portal-2027-Pulso/Pulso.mp4) · [Legendas em português](Portal.srt)

![Campanha Pulso](Capa.jpg)

**90 segundos • 1920 × 1080 • 30 fps • Narração e efeitos sonoros**

O filme apresenta o portal repaginado, a plataforma de aperfeiçoamento Lidera UMADEMATS e a Jornada Bíblica. As telas das áreas restritas mostram conteúdo de demonstração.

| Tempo | Cena |
| --- | --- |
| 00:00 | Fotos dos encontros, letras animadas e digitação do endereço |
| 00:04 | Rolagem da capa aos cartões no computador e no celular |
| 00:14,5 | Lidera UMADEMATS, formação e materiais de apoio |
| 00:42 | O celular cai do Lidera e aterrissa na Jornada Bíblica |
| 00:48 | O mascote atravessa os destaques de 66 livros e 14 mundos |
| 00:57 | Origens, Gênesis, marcações e selos |
| 01:19,6 | Retorno ao portal e convite de acesso |

![Cenas do filme](Cenas.jpg)

## Editar no Remotion

Extraia Projeto.zip e Telas.zip na mesma pasta, unindo os diretórios public. Audio.zip é opcional e contém a voz e os efeitos separados. A mixagem final já está em public/mix.wav. O arquivo src/index.tsx controla a animação de cada quadro. Em data.json ficam os tempos e a locução. A fonte Anton e sua licença acompanham o projeto.

Use Node.js, Chromium e FFmpeg. O script de molduras usa Bash, curl e 7zz para obter as imagens do [Apple Design Resources](https://developer.apple.com/design/resources/).

~~~sh
bash molduras.sh
npm ci
npm run dev
~~~

Para exportar, execute npm run render. A composição Portal086 gera out/video.mp4. Para instalar as molduras manualmente, salve MacBook Air M5 15-inch Silver.png como public/mac.png e iPhone 16 Pro Max - Natural Titanium - Portrait.png como public/phone.png.

[Ver a edição anterior](../Portal-2027-Fluido)
