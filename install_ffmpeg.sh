#!/usr/bin/env bash

mkdir -p /opt/ffmpeg
cd /opt/ffmpeg

curl -L https://johnvansickle.com/ffmpeg/releases/ffmpeg-release-amd64-static.tar.xz -o ffmpeg.tar.xz
tar -xf ffmpeg.tar.xz --strip-components=1

chmod +x ffmpeg ffprobe

ln -s /opt/ffmpeg/ffmpeg /usr/local/bin/ffmpeg
ln -s /opt/ffmpeg/ffprobe /usr/local/bin/ffprobe