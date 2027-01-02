# O novo Portal UMADEMATS 2027

[Baixar o filme de 90 segundos](https://raw.githubusercontent.com/mblarson/videoslidera/main/Portal-2027-Premiere/Portal-2027.mp4) · [Decupagem](Decupagem.md) · [Legendas](Portal.srt)

![Portal](Capa.jpg)

A abertura e a assinatura foram animadas com HyperFrames. Novos modelos de notebook e celular foram construídos no Blender com referências ao MacBook e ao iPhone. Os giros da abertura dos produtos usam sequências de câmera 3D. Nos outros planos, o Remotion anima renders individuais e recortes das telas para mostrar a navegação. Os dados das áreas restritas são demonstrativos. A locução e o rock instrumental vêm da edição Portal Repaginado.

## Edição

Extraia os ZIPs na mesma pasta. Com Node.js, Chromium e FFmpeg disponíveis, execute npm ci e depois npm run render. A montagem está em src/index.tsx e os tempos em data.json. Os arquivos pré-renderizados estão incluídos.

Para recriar os aparelhos com Blender 5.0.1, rode o script abaixo numa pasta do projeto sem os renders em public/M*.png, public/P*.png e public/orbit. Guarde as capturas originais em letras minúsculas. Para recriar os títulos, edite titles/index.html e renderize com o HyperFrames.

~~~sh
blender --offline-mode -b -P atelier.py
npx hyperframes@0.10.87 render titles -o public/titles.mp4 --fps 30 --workers 2 --no-browser-gpu
~~~
