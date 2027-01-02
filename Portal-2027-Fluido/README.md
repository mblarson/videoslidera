# Portal UMADEMATS 2027 • Navegação

[Baixar o vídeo completo](https://raw.githubusercontent.com/mblarson/videoslidera/main/Portal-2027-Fluido/Portal-Fluido.mp4) · [Legendas](Portal.srt)

![Portal no computador e celular](Capa.jpg)

Full HD • 90 segundos • 30 fps • Voz e efeitos de entrada

O Lidera UMADEMATS é a plataforma de aperfeiçoamento para líderes. Nela serão publicados materiais e vídeos para apoiar os líderes na aplicação do padrão UMADEMATS com os jovens de suas igrejas. As capturas das áreas restritas usam conteúdo demonstrativo.

## Projeto editável

Extraia Projeto.zip e Telas.zip na mesma pasta. O áudio final está em public/mix.wav. Audio.zip contém a locução e os efeitos em faixas separadas. A edição usa Remotion com abertura e encerramento do HyperFrames.

As molduras oficiais vêm de [Apple Design Resources](https://developer.apple.com/design/resources/). O script molduras.sh baixa os arquivos diretamente da Apple. Execute na pasta do projeto com Node.js, Chromium, curl, 7zz e FFmpeg disponíveis.

~~~sh
bash molduras.sh
npm ci
npm run render
~~~

Para instalação manual, coloque MacBook Air M5 15-inch Silver.png em public/mac.png e iPhone 16 Pro Max - Natural Titanium - Portrait.png em public/phone.png. O roteiro está em data.json e as entradas em src/index.tsx.

## Movimento e navegação

A composição de 90 segundos usa capturas do portal em janelas de computador e celular. Em src/index.tsx, panel controla a perspectiva e desloca o conteúdo dentro dos limites de cada tela. Os tempos de entrada acompanham data.json. As demonstrações do Lidera incluem exemplos de materiais de apoio.

| Trecho | Ação |
| --- | --- |
| 00–04 s | Digitação do endereço |
| 04–14,5 s | Da capa aos cartões de acesso, com rolagem independente em cada aparelho |
| 14,5–38 s | Lidera, cursos e materiais de demonstração |
| 38–45 s | Queda do celular e mudança de verde para azul aos 42 segundos |
| 45–79,6 s | Jornada Bíblica, mapa, leitura e progresso |
| 79,6–90 s | Retorno ao portal nos dois aparelhos e assinatura |
