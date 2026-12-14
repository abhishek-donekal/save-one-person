import subprocess,json
T=json.load(open('t.json'))['starts']
S=[('sock.mp4',0.0,0,2.55),('sock.mp4',3.5,2.55,5.95),('earring.mp4',0.6,5.95,9.05),('earbud.mp4',5.4,9.05,11.72),('kidneys.mp4',3.0,11.72,16.6),('ask0.png',0,16.6,18.96),('ask1.png',0,18.96,22.18),('ask2.png',0,22.18,24.19),('end.png',0,24.19,27.4)]
for i,(src,ss,a,b) in enumerate(S):
    d=round(b-a,3); nf=int(round(b*30))-int(round(a*30))
    if src.startswith('ask'):
        cmd=['ffmpeg','-y','-v','error','-loop','1','-framerate','30','-i',src,'-vf','format=yuv420p']
    elif src.endswith('.png'):
        cmd=['ffmpeg','-y','-v','error','-loop','1','-framerate','30','-i',src,'-vf',f"scale=1134:2016,zoompan=z='1+0.035*on/{nf}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuv420p"]
    else:
        cmd=['ffmpeg','-y','-v','error','-ss',str(ss),'-i',src,'-vf','scale=1080:1920:flags=lanczos,fps=30,format=yuv420p,setsar=1','-an']
    subprocess.run(cmd+['-frames:v',str(nf),'-c:v','libx264','-preset','veryfast','-crf','18',f'sc{i}.mp4'],check=True)
open('l.txt','w').write(''.join(f"file sc{i}.mp4\n" for i in range(len(S))))
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-i','l.txt','-c','copy','base.mp4'],check=True)
scene_end={0:2.55,1:3.793,2:5.95,3:7.29,4:9.05,5:10.362,6:11.72,7:13.138,8:14.585,9:16.6}
caps=[(0,0,2.55)]+[(i,T[i],scene_end[i]) for i in range(1,10)]
inputs=['-i','base.mp4','-i','frame.png']+sum([['-i',f'cap{i}.png'] for i,_,_ in caps],[])
fc="[0][1]overlay=enable='lt(t,16.6)'[v0]"
for k,(i,a,b) in enumerate(caps):
    fc+=f";[v{k}][{k+2}]overlay=enable='between(t,{a},{b-0.001})'[v{k+1}]"
v=f"v{len(caps)}"
fl=[]
for c in [2.55,5.95,9.05,11.72,16.6,24.19]:
    for a,b,al in [(c,c+0.034,1.0),(c+0.034,c+0.1,0.6),(c+0.1,c+0.167,0.25)]:
        fl.append(f"drawbox=x=0:y=0:w=iw:h=ih:color=white@{al}:t=fill:enable='between(t,{a:.3f},{b:.3f})'")
fc+=f";[{v}]"+','.join(fl)+"[vf]"
inputs+=['-i','vo_tight.wav','-i','music.wav']
ai=len(caps)+2
fc+=f";[{ai}]apad=whole_dur=27.4,asplit[a1][a2];[{ai+1}]volume=-13dB,atrim=0:27.4[m];[m][a2]sidechaincompress=threshold=0.04:ratio=5:attack=15:release=350[md];[a1][md]amix=inputs=2:duration=first:normalize=0,afade=t=out:st=26.2:d=1.2[a]"
subprocess.run(['ffmpeg','-y','-v','error']+inputs+['-filter_complex',fc,'-map','[vf]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','192k','-t','27.4','fun.mp4'],check=True)
