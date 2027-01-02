"""Teste sem rede, créditos ou credenciais. A voz de teste é a da edição anterior."""
import json, tempfile, subprocess, sys, zipfile
from pathlib import Path
import narrar as app

folder=Path(sys.argv[1]).resolve()
with tempfile.TemporaryDirectory() as t:
    t=Path(t)
    with zipfile.ZipFile(folder/'Audio.zip') as z:
        for name in ['locucao.wav','sfx.wav']:(t/name).write_bytes(z.read(name))
    app.ff('-i',t/'locucao.wav','-ac',1,'-ar',48000,t/'src.wav')
    for end in [10,90]:
        rows=[x for x in json.loads((app.ROOT/'roteiro.json').read_text()) if x[0]<end]
        text,spans=app.payload(rows)
        times=[0.]*(len(text)+1)
        for i,(a,b) in enumerate(spans):
            start=rows[i][0];stop=rows[i+1][0] if i+1<len(rows) else end
            for j in range(a,b+1):times[j]=start+(stop-start)*(j-a)/(b-a)
        app.ff('-i',t/'src.wav','-t',end,t/'ref.wav')
        app.render(rows,end,t/'ref.wav',dict(characters=list(text),character_start_times_seconds=times[:-1],character_end_times_seconds=times[1:]),t)
        app.mix(folder,t,end,t/'sfx.wav',folder/'Pulso.mp4')
        v=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',t/'Pulso-ElevenLabs.mp4']))['streams']
        assert len(v)==2 and int(v[0]['nb_frames'])==30*end and abs(float(v[1]['duration'])-end)<.03
        assert len(json.loads((t/'tempos.json').read_text()))==len(rows)
        print('OK',end,len(rows))
