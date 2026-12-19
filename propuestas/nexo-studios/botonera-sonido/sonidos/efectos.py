# Deja los 32 efectos reales (de myinstants.com) nivelados en <carpeta>/fx. Uso: python3 efectos.py <carpeta>  (los crudos van en <carpeta>/raw)
import subprocess,sys
import os
R=sys.argv[1]+'/raw/';O=sys.argv[1]+'/fx/';os.makedirs(O,exist_ok=True)
AQUI=os.path.dirname(os.path.abspath(__file__))
L=dict(l.strip().split('|') for l in open(os.path.join(AQUI,'efectos.txt')))
# id: (filtro previo, duración máx, fade out, formato)
ESP={'aplausos':(4.5,1.0),'ovacion':(6.2,1.0),'riser':(8,0.3),'gol':(9,1.5),'sirena':(8,1.0),'box':(4,1.0),'telefono':(3.6,0.2),
 'notif':(2,0.5),'fanfarria':(7,0.5),'redoble':(7.6,0.5),'ding':(2.5,0.8),'impacto':(3,0.8),'platillo':(3,1),'grillos':(5,0.8),'badum':(3.4,0.6),'correcto':(1.3,0.2)}
LOOP={'tictac':3.0,'bombo':16.0,'hinchada':11.0}
def run(a):
  r=subprocess.run(['ffmpeg','-nostdin','-v','error','-y']+a,capture_output=True,text=True)
  if r.returncode: print(a,r.stderr);sys.exit(1)
NORM='loudnorm=I=-16:TP=-1.5:LRA=11'
SR='silenceremove=start_periods=1:start_threshold=-50dB'
for id,f in L.items():
  src=R+f
  if id=='censura':
    run(['-ss','0.05','-i',src,'-af','volume=0.5','-ac','1','-ar','44100','-t','0.4','-c:a','pcm_s16le',O+id+'.wav']);continue
  if id=='latidos':
    run(['-i',src,'-af',NORM,'-ac','1','-ar','44100','-c:a','pcm_s16le',O+id+'.wav']);continue
  if id=='final':
    s=R+L['silbato']
    run(['-i',s,'-i',s,'-i',s,'-filter_complex',
      '[0]atrim=0:0.32,afade=t=out:st=0.26:d=0.06,apad=pad_dur=0.22[a];[1]atrim=0:0.32,afade=t=out:st=0.26:d=0.06,apad=pad_dur=0.3[b];[2]atrim=0:1.0[c];[a][b][c]concat=n=3:v=0:a=1,'+NORM,
      '-ac','1','-ar','44100','-b:a','128k',O+id+'.mp3']);continue
  if id in LOOP:
    d=LOOP[id];run(['-i',src,'-af',f'{SR},atrim=0:{d},afade=t=in:d=0.02,afade=t=out:st={d-0.04}:d=0.04,{NORM}','-ac','1','-ar','44100','-c:a','pcm_s16le' if id=='tictac' else 'libmp3lame','-b:a','128k',O+id+('.wav' if id=='tictac' else '.mp3')]);continue
  af=SR
  if id in ESP: d,fo=ESP[id];af+=f',atrim=0:{d},afade=t=out:st={max(0,d-fo)}:d={fo}'
  run(['-i',src,'-af',af+','+NORM,'-ac','1','-ar','44100','-b:a','128k',O+id+'.mp3'])
print('ok')
