# Pulso • Locução com ElevenLabs

O vídeo usa português brasileiro com voz masculina e efeitos sem música. O roteiro possui 25 falas. O modo completo usa o vídeo de Pulso.mp4 e substitui apenas a trilha de áudio. O arquivo publicado permanece intacto.

## Acesso

Crie uma [chave restrita no ElevenLabs](https://elevenlabs.io/app/settings/api-keys) com Text to Speech e leitura de vozes. Use uma voz e um plano com licença adequada à publicação. Nunca salve a chave em código, chat ou arquivos do repositório.

Para usar o GitHub Actions, configure o [segredo ELEVENLABS_API_KEY](https://github.com/mblarson/videoslidera/settings/secrets/actions/new). O campo voice_id aceita um ID de voz disponível na conta. Se ficar vazio, o script procura uma voz masculina com indicação brasileira na biblioteca e interrompe a operação se não encontrar uma correspondência.

Execute pulso-elevenlabs.yml manualmente na branch main. O modo verificar testa a leitura de vozes sem sintetizar áudio. O modo previa gera os 10 primeiros segundos. O modo completo gera os 90 segundos. Cada geração envia o texto à ElevenLabs e consome créditos. Os artefatos de uma execução em repositório público ficam disponíveis para download por sete dias. Para material privado, execute localmente.

## Uso local

Com Python 3.10+, FFmpeg e FFprobe instalados, entre na pasta ElevenLabs. Mantenha Pulso.mp4 e Audio.zip na pasta acima. O script pede a chave sem eco no terminal, ou lê ELEVENLABS_API_KEY e, opcionalmente, ELEVENLABS_VOICE_ID do ambiente.

~~~sh
python3 test_local.py ..
python3 narrar.py verificar
python3 narrar.py previa
python3 narrar.py completo
~~~

O teste local usa a locução anterior com tempos simulados e não consulta a API. A síntese usa Eleven Multilingual v2 com marcações por caractere. O script ajusta a duração das falas, preserva os efeitos estéreo e escreve voz.wav, mix.wav, tempos.json e Pulso-ElevenLabs.mp4 em saida/. Faça uma cópia da prévia antes de gerar o vídeo completo. A pasta .cache guarda as respostas localmente para reaproveitamento. No GitHub, cada execução começa sem cache.
