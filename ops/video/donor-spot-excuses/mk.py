import subprocess,json
T=json.load(open('t.json'))
END=25.0
S=[('needle.mp4',5.0,0,3.72),('busy.mp4',0.3,3.72,6.04),('needle.mp4',1.2,6.04,8.64),('where.mp4',0.3,8.64,12.2),('g0.png',0,12.2,13.29),('g1.png',0,13.29,16.64),('ask0.png',0,16.64,19.0),('ask1.png',0,19.0,21.5),('end.png',0,21.5,END)]
for i,(src,ss,a,b) in enumerate(S):
    nf=int(round(b*30))-int(round(a*30))
    if src.startswith(('g','ask')): cmd=['ffmpeg','-y','-v','error','-loop','1','-framerate','30','-i',src,'-vf','format=yuv420p']
    elif src.endswith('.png'): cmd=['ffmpeg','-y','-v','error','-loop','1','-framerate','30','-i',src,'-vf',f"scale=1134:2016,zoompan=z='1+0.035*on/{nf}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuv420p"]
    elif src=='busy.mp4': cmd=['ffmpeg','-y','-v','error','-ss',str(ss),'-i',src,'-loop','1','-i','mask.png','-filter_complex','[0]scale=1080:1920:flags=lanczos,fps=30,setsar=1,split[a][b];[b]gblur=sigma=28[bb];[1]format=gray,fps=30[m];[a][m]alphamerge[am];[bb][am]overlay=shortest=1,format=yuv420p','-an']
    else: cmd=['ffmpeg','-y','-v','error','-ss',str(ss),'-i',src,'-vf','scale=1080:1920:flags=lanczos,fps=30,format=yuv420p,setsar=1','-an']
    subprocess.run(cmd+['-frames:v',str(nf),'-c:v','libx264','-preset','veryfast','-crf','18',f'sc{i}.mp4'],check=True)
open('l.txt','w').write(''.join(f"file sc{i}.mp4\n" for i in range(len(S))))
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-i','l.txt','-c','copy','base.mp4'],check=True)
caps=[('c0.png',0,3.72),('n0a.png',T[1],T[2]),('n0b.png',T[2],6.04),('n1a.png',T[3],T[4]),('n1b.png',T[4],8.64),('n2a.png',T[5],T[6]),('n2b.png',T[6],12.2)]
inputs=['-i','base.mp4','-i','frame.png']+sum([['-i',c] for c,_,_ in caps],[])
fc="[0][1]overlay=enable='lt(t,12.2)'[v0]"
for k,(c,a,b) in enumerate(caps): fc+=f";[v{k}][{k+2}]overlay=enable='between(t,{a},{b-0.001})'[v{k+1}]"
fl=[]
for c in [3.72,6.04,8.64,12.2,16.64,21.5]:
    for a,b,al in [(c,c+0.034,1.0),(c+0.034,c+0.1,0.6),(c+0.1,c+0.167,0.25)]:
        fl.append(f"drawbox=x=0:y=0:w=iw:h=ih:color=white@{al}:t=fill:enable='between(t,{a:.3f},{b:.3f})'")
fc+=f";[v{len(caps)}]"+','.join(fl)+"[vf]"
ai=len(caps)+2; inputs+=['-i','vo_tight.wav','-i','music.wav']
fc+=f";[{ai}]apad=whole_dur={END},asplit[a1][a2];[{ai+1}]volume=-13dB,atrim=0:{END}[m];[m][a2]sidechaincompress=threshold=0.04:ratio=5:attack=15:release=350[md];[a1][md]amix=inputs=2:duration=first:normalize=0,afade=t=out:st={END-1.2}:d=1.2[a]"
subprocess.run(['ffmpeg','-y','-v','error']+inputs+['-filter_complex',fc,'-map','[vf]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','192k','-t',str(END),'ex.mp4'],check=True)
