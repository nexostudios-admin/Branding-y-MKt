"""Arma el video del receso: placas (placas.js) + transiciones + música tropical (musica.py).
Uso: python3 -I video.py <carpeta_tmp>  ->  Receso_TercerTiempo_27-12_1920x1080.mp4"""
import sys, os, subprocess, glob
D = os.path.dirname(os.path.abspath(__file__)); T = sys.argv[1]; os.makedirs(T, exist_ok=True)
subprocess.run(['node', os.path.join(D, 'placas.js'), T], check=True, env={**os.environ, 'NODE_PATH': '/opt/node-tools/node_modules'})
P = sorted(glob.glob(os.path.join(T, 'p*.png')))
DUR = [5, 6.5] + [4.8] * 6 + [5.5] + [4.3] * 4 + [5]; X = 0.6
TR = ['fade', 'slideleft', 'circleopen', 'slideup', 'fadeblack', 'wiperight', 'smoothleft', 'circlecrop', 'fade', 'slideleft', 'slideleft', 'slideleft', 'fadeblack']
total = sum(DUR) - X * (len(DUR) - 1)
subprocess.run([sys.executable, '-I', os.path.join(D, 'musica.py'), 'receso', str(round(total, 2))], check=True)
args = ['ffmpeg', '-y', '-v', 'error']
for p, d in zip(P, DUR): args += ['-loop', '1', '-framerate', '30', '-t', str(d), '-i', p]
args += ['-i', os.path.join(D, 'audio', 'musica_receso.wav')]
f = [f'[{i}:v]format=yuv420p,setsar=1[v{i}]' for i in range(len(P))]; prev = 'v0'; off = 0
for i in range(1, len(P)):
    off += DUR[i - 1] - X; f.append(f'[{prev}][v{i}]xfade=transition={TR[i-1]}:duration={X}:offset={off:.2f}[x{i}]'); prev = f'x{i}'
args += ['-filter_complex', ';'.join(f), '-map', f'[{prev}]', '-map', f'{len(P)}:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '24', '-tune', 'stillimage',
         '-r', '30', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', os.path.join(D, 'Receso_TercerTiempo_27-12_1920x1080.mp4')]
subprocess.run(args, check=True); print('ok', round(total, 1))
