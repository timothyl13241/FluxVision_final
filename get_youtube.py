#!/usr/bin/python3
# -*- coding: utf-8 -*-
import subprocess
import sys
import os
import pickle
import time

abs_path = os.path.dirname(os.path.abspath(__file__)) + "/"

def get_video(url):
    subprocess.run([
        'yt-dlp',
        '--format', 'bestvideo+bestaudio/best',
        '--output', abs_path + 'video.mp4',
        '--no-playlist',
        url
    ], check=True)

if __name__ == '__main__':
    url = sys.argv[1]
    get_video(url)
