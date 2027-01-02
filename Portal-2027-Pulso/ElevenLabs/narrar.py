"""Locução do Pulso. Python 3.10+, FFmpeg e FFprobe. Nenhuma chave no projeto."""
import argparse, base64, getpass, hashlib, json, os, re, subprocess, sys, tempfile, wave, zipfile
from pathlib import Path
from urllib import request, error, parse

ROOT = Path(__file__).resolve().parent
HZ = 48000
MODEL = 'eleven_multilingual_v2'
class NoRedirect(request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

def api(path, data=None):
    key = os.environ.get('ELEVENLABS_API_KEY')
    if not key and sys.stdin.isatty():
        key = getpass.getpass('Chave ElevenLabs (oculta): ')
    if not key:
        raise SystemExit('Configure ELEVENLABS_API_KEY.')
    if key.strip().startswith(('ELEVENLABS_API_KEY=', 'Bearer ', 'xi-api-key:')) or key.strip()[:1] in ('"', "'"):
        raise SystemExit('O segredo contém prefixo ou aspas. Salve apenas a chave.')
    req = request.Request('https://api.elevenlabs.io/'+path,
        data=None if data is None else json.dumps(data).encode(),
        headers={'xi-api-key':key.strip(), 'Content-Type':'application/json'})
    try:
        with request.build_opener(NoRedirect()).open(req, timeout=180) as res:
            return json.load(res)
    except error.HTTPError as e:
        try:
            detail=json.loads(e.read()).get("detail",{})
        except ValueError:
            detail={}
        code=detail.get("status","") if isinstance(detail,dict) else ""
        allowed={"invalid_api_key","missing_permissions","quota_exceeded","detected_unusual_activity","invalid_authorization_header","unauthorized","ip_not_allowed","restricted_api_key","invalid_key","insufficient_permissions","api_key_disabled","invalid_api_key_scope","rate_limit_exceeded","voice_not_found","paid_plan_required","invalid_credentials","free_user_not_allowed"}
        reason=code if code in allowed else "outro"
        if "voices_read" in str(detail): reason+=" (voices_read)"
        raise SystemExit(f"ElevenLabs HTTP {e.code} • {reason}")
    except (error.URLError,TimeoutError):
        raise SystemExit('Falha de conexão com ElevenLabs. Confira o histórico de geração antes de repetir.')

def select_voice():
    url='v2/voices?page_size=100&gender=male&language=pt'
    ranked=[]
    while url:
        res=api(url)
        for v in res['voices']:
            labels=v.get('labels') or {}
            if labels.get('gender')!='male' or v.get('category') in ('cloned','generated') or v.get('is_legacy'):
                continue
            langs=[l for l in (v.get('verified_languages') or []) if l.get('language')=='pt']
            desc=str(labels.get('accent',''))+' '+str(langs)
            if not re.search('brasil|brazil|pt[-_]br',desc,re.I):
                continue
            score=sum(t in str(labels).lower() for t in ['advertisement','energetic','warm','confident','young','social_media'])
            ranked.append((score,v['voice_id']))
        token=res.get('next_page_token')
        url='v2/voices?page_size=100&gender=male&language=pt&next_page_token='+parse.quote(token,safe='') if token and res.get('has_more') else None
    if not ranked:
        raise SystemExit('Não encontrei voz masculina brasileira identificada. Escolha uma voz licenciada na biblioteca e indique ELEVENLABS_VOICE_ID.')
    return max(ranked)[1]

def ff(*args):
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*map(str,args)],check=True)

def payload(rows):
    text=''; spans=[]
    for i,(_,line,_) in enumerate(rows):
        line=re.sub(r'\bLidera\b', 'Lidéra', line, flags=re.IGNORECASE)
        if i: text+=' ' if line[:1].islower() else '\n'
        spans.append((len(text),len(text)+len(line)))
        text+=line
    return text,spans

def render(rows,end,source,alignment,out):
    text,spans=payload(rows)
    if ''.join(alignment['characters'])!=text:
        raise SystemExit('Alinhamento divergente. Resposta guardada para revisão local.')
    starts=alignment['character_start_times_seconds']
    stops=alignment['character_end_times_seconds']
    if len(starts)!=len(text) or len(stops)!=len(text): raise ValueError('Alinhamento incompleto')
    # Divide na pausa entre falas sem truncar consoantes finais.
    cuts=[0.0]+[(stops[a-1]+starts[b])/2 for (_,a),(b,_) in zip(spans,spans[1:])]
    with wave.open(str(source)) as wav:
        if (wav.getframerate(),wav.getnchannels(),wav.getsampwidth())!=(HZ,1,2):
            raise ValueError('Formato esperado: PCM 48 kHz mono 16 bits')
        raw=wav.readframes(wav.getnframes())
    cuts.append(len(raw)/(HZ*2))
    output=bytearray(end*HZ*2)
    report=[]
    for i,(t,line,_) in enumerate(rows):
        stop=rows[i+1][0] if i+1<len(rows) else end
        room=stop-t-.13
        start=max(cuts[i], starts[spans[i][0]]-.055)
        last=min(cuts[i+1],stops[spans[i][1]-1]+.075)
        dur=last-start
        if dur<=0 or room<=0: raise ValueError('Tempos inválidos')
        ratio=max(.91,min(1.0,dur/(room*.92))) if dur<room else dur/room
        if ratio>1.28: raise SystemExit(f'Fala {i+1} longa demais. Ajuste a locução antes de acelerar.')
        segment=raw[round(start*HZ)*2:round(last*HZ)*2]
        audio=subprocess.run(['ffmpeg','-v','error','-f','s16le','-ar',str(HZ),'-ac','1','-i','pipe:0',
            '-af',f'atempo={ratio:.6f},afade=t=in:d=0.005,areverse,afade=t=in:d=0.012,areverse',
            '-f','s16le','pipe:1'],input=segment,stdout=subprocess.PIPE,check=True).stdout
        offset=round((t+.055)*HZ)*2
        if not audio or offset+len(audio)>round(stop*HZ)*2: raise ValueError('Fala fora da cena')
        output[offset:offset+len(audio)]=audio
        report.append(dict(cena=i+1,inicio=t,duracao=round(len(audio)/(2*HZ),3),velocidade=round(ratio,3)))
    with wave.open(str(out/'voz.wav'),'wb') as dst:
        dst.setparams((1,2,HZ,0,'NONE','NONE'));dst.writeframes(output)
    (out/'tempos.json').write_text(json.dumps(report,indent=2))

def mix(folder,out,end,sfx,video):
    # Duplica a voz nos dois canais e preserva o panorama dos efeitos.
    ff('-i',out/'voz.wav','-i',sfx,'-filter_complex',
       '[0:a]pan=stereo|c0=c0|c1=c0,loudnorm=I=-16:TP=-2:LRA=6,aresample=48000[v];[v][1:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.96:latency=1',
       '-t',end,out/'mix.wav')
    ff('-i',video,'-i',out/'mix.wav','-map','0:v:0','-map','1:a:0','-t',end,*(['-c:v','copy'] if end==90 else ['-c:v','libx264','-preset','veryfast','-crf','17','-threads','3']),'-c:a','aac','-b:a','192k','-movflags','+faststart',out/'Pulso-ElevenLabs.mp4')

def main():
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=['verificar','previa','completo'])
    p.add_argument('--pasta',type=Path,default=ROOT.parent)
    p.add_argument('--saida',type=Path,default=ROOT/'saida')
    args=p.parse_args()
    folder=args.pasta.resolve()
    if args.mode=='verificar':
        api('v2/voices?page_size=1')
        print('Conexão e leitura de vozes confirmadas. Nenhuma síntese solicitada.')
        return
    rows=json.loads((ROOT/'roteiro.json').read_text())
    end=10 if args.mode=='previa' else 90
    rows=[r for r in rows if r[0]<end]
    text,_=payload(rows)
    out=args.saida.resolve();out.mkdir(parents=True,exist_ok=True)
    video=folder/'Pulso.mp4'
    if not video.is_file():raise SystemExit('Pulso.mp4 ausente')
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp);sfx=tmp/'sfx.wav'
        with zipfile.ZipFile(folder/'Audio.zip') as z:sfx.write_bytes(z.read('sfx.wav'))
        voice=os.environ.get('ELEVENLABS_VOICE_ID','').strip() or select_voice()
        if not re.fullmatch('[A-Za-z0-9_-]{10,64}',voice):raise SystemExit('ID de voz inválido')
        body=dict(text=text,language_code='pt',model_id=MODEL,
            voice_settings=dict(stability=.41,similarity_boost=.80,style=.20,use_speaker_boost=True,speed=.94))
        cache=ROOT/'.cache';cache.mkdir(exist_ok=True,mode=0o700)
        filename=cache/(hashlib.sha256((voice+json.dumps(body)).encode()).hexdigest()+'.json')
        if not filename.exists():
            result=api('v1/text-to-speech/'+voice+'/with-timestamps?output_format=mp3_44100_128',body)
            filename.write_text(json.dumps(result))
        result=json.loads(filename.read_text())
        (tmp/'source.mp3').write_bytes(base64.b64decode(result['audio_base64'],validate=True))
        ff('-i',tmp/'source.mp3','-ar',HZ,'-ac',1,tmp/'src.wav')
        render(rows,end,tmp/'src.wav',result['alignment'],out)
        mix(folder,out,end,sfx,video)
        print(f'Gerado vídeo de {end}s com {len(rows)} falas.')
if __name__=='__main__':main()
