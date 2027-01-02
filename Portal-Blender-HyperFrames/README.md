# Portal UMADEMATS 2027 · Blender + HyperFrames

[Baixar o filme em Full HD](https://raw.githubusercontent.com/mblarson/videoslidera/main/Portal-Blender-HyperFrames/UMADEMATS-3D.mp4) · [Legendas](Legendas-086.srt) · [Versão Remotion](../Portal-Motion-086-V2)

![Jornada Bíblica](Capa.jpg)

90 segundos, 1920 × 1080, 30 fps. A edição combina 12 renders do celular no Blender com animação de texto, aparelhos e transições no HyperFrames. Usa a mesma locução e trilha da V2. As telas de áreas restritas usam conteúdo demonstrativo.

## Editar

Extraia Projeto.zip e Renders.zip na mesma pasta, unindo as pastas assets. Abra index.html para editar a montagem e o texto na lista beats. O arquivo beats.json preserva o roteiro de referência. Execute na pasta do projeto com Node.js, Chrome e FFmpeg disponíveis.

~~~sh
npx hyperframes@0.10.87 render . -o video.mp4 --fps 30 --workers 2 --no-browser-gpu
~~~

Studio.blend contém o celular e o cenário. Para recriar as 12 poses a partir dos arquivos originais, extraia apenas Projeto.zip numa pasta nova e execute nela com Blender 5.0.1.

~~~sh
blender --offline-mode -b -P studio.py
~~~

O script mantém renders já existentes. A geração local dispensa serviços externos.
