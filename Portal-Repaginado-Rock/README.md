# Portal UMADEMATS 2027 • Repaginado

[Vídeo completo em Full HD](https://raw.githubusercontent.com/mblarson/videoslidera/main/Portal-Repaginado-Rock/Portal-Rock.mp4) · [Legendas em português](Portal.srt)

![Portal em duas telas](Capa.jpg)

90 segundos • 30 fps • 1920 × 1080

A abertura combina o convite falado com a digitação do endereço. O filme reúne telas de computador e celular em 26 trechos com câmera em perspectiva no HyperFrames, incluindo renders do Blender. A trilha de rock instrumental e a locução masculina foram geradas para esta edição. As áreas de acesso restrito usam conteúdo de demonstração.

## Projeto

Extraia Projeto.zip e Audio-3D.zip no mesmo diretório, unindo as pastas assets. Edite a sequência data no index.html. O arquivo data.json registra o roteiro utilizado para a locução. Com Node.js, Chromium e FFmpeg disponíveis, execute na pasta do projeto.

~~~sh
npx hyperframes@0.10.87 render . -o video.mp4 --fps 30 --workers 2 --no-browser-gpu
~~~

Studio.blend e studio.py contêm a cena e o gerador das poses do aparelho no Blender 5.0.1. Os renders usados estão em assets. A animação de câmera e a montagem ficam no index.html.
