#!/usr/bin/env bash
# Usage: bash render.sh <work_dir>   (run make_scenes.py <work_dir> and make_music.py <work_dir> first)
set -e
W=${1:-reel_build}; cd "$W"; rm -f list.txt
for spec in s1:3.5 s2:3.5 s3:3.5 s4:3.5 s5:3.5 s6:5; do
  n=${spec%%:*}; d=${spec##*:}; fr=$(python3 -c "print(int($d*30))"); fo=$(python3 -c "print($d-0.35)")
  ffmpeg -y -loglevel error -i frames/$n.png -vf "scale=2160:3840,zoompan=z='1+0.05*on/$fr':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=$fr:s=1080x1920:fps=30,fade=t=in:st=0:d=0.35:color=0xFFF6DC,fade=t=out:st=$fo:d=0.35:color=0xFFF6DC,format=yuv420p" -frames:v $fr -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p tmp_$n.mp4
  mv tmp_$n.mp4 $n.mp4; echo "file '$n.mp4'" >> list.txt
done
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy video_noaudio.mp4
ffmpeg -y -loglevel error -i video_noaudio.mp4 -i music.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest reel_with_music.mp4
ffmpeg -y -loglevel error -i video_noaudio.mp4 -f lavfi -i anullsrc=r=44100:cl=stereo -map 0:v -map 1:a -c:v copy -c:a aac -b:a 128k -shortest reel_no_music.mp4
echo done
