set -e
seg(){ # img start end zoom
 d=$(python3 -c "print(round($3-$2,3))"); n=$(python3 -c "print(int(round(($3-$2)*30)))")
 ffmpeg -y -v error -loop 1 -framerate 30 -i $1 -vf "scale=1188:2112,zoompan=z='1+$4*on/$n':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuv420p" -frames:v $n -c:v libx264 -preset veryfast -crf 20 $5
}
seg c1.png 0 3.35 0.05 v1.mp4
seg c2.png 3.35 7.8 0.06 v2.mp4
seg c3.png 7.8 12.15 0.06 v3.mp4
seg c4.png 12.15 18.0 0.03 v4.mp4
seg c4b.png 18.0 22.0 0.03 v5.mp4
seg c5.png 22.0 26.4 0.03 v6.mp4
printf "file v%s.mp4\n" 1 2 3 4 5 6 > l.txt
ffmpeg -y -v error -f concat -i l.txt -c copy vid.mp4
ffmpeg -y -v error -i vid.mp4 -i vo_tight.wav -i music.wav -filter_complex "[1]apad=whole_dur=26.4,asplit[v1][v2];[2]volume=-22dB,atrim=0:26.4[m];[m][v2]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=400[md];[v1][md]amix=inputs=2:duration=first:normalize=0,afade=t=out:st=25.2:d=1.2[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest donor-spot.mp4
