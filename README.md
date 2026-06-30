# 🎬 YouTube Downloader

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![yt-dlp](https://img.shields.io/badge/Powered%20by-yt--dlp-red)
![License](https://img.shields.io/badge/License-MIT-green)

A lightweight Python application for downloading **YouTube playlists**
or **individual YouTube videos** using **yt-dlp**.

------------------------------------------------------------------------

## ✨ Features

-   📺 Download one or more YouTube playlists
-   🎥 Download one or more individual YouTube videos
-   🎬 Automatically downloads the best available quality (up to
    **1080p**)
-   🔊 Merges video and audio into a single MP4 file
-   📂 Automatically creates a folder for each playlist
-   ⚡ Supports concurrent fragment downloads
-   ✅ Continues downloading even if one video fails

------------------------------------------------------------------------

## 📦 Requirements

-   Python **3.9+**
-   **yt-dlp**
-   **FFmpeg**

------------------------------------------------------------------------

## 🚀 Installation

### Clone the repository

``` bash
git clone https://github.com/jaaferklila/youtube-downloader.git
cd youtube-downloader
```

### Install dependencies

``` bash
pip install -r requirements.txt
```

### Install FFmpeg (Ubuntu/Debian)

``` bash
sudo apt update
sudo apt install ffmpeg
```

------------------------------------------------------------------------

## ▶️ Usage

Run:

``` bash
python play.py
```

Choose a mode:

``` text
==== YouTube Downloader ====

Please choose a download mode:

  playlist : Download one or more YouTube playlists
  single   : Download one or more YouTube videos

Type 'playlist' or 'single':
```

### Playlist mode

1.  Type `playlist`
2.  Paste playlist URLs one by one.
3.  Type `done` when finished.

### Single video mode

1.  Type `single`
2.  Paste video URLs one by one.
3.  Type `done` when finished.

------------------------------------------------------------------------

## 📁 Output

### Playlist

``` text
Playlist Name/
├── 001 - Video 1.mp4
├── 002 - Video 2.mp4
└── ...
```

### Single videos

``` text
Video Title.mp4
```

------------------------------------------------------------------------

## 📂 Project Structure

``` text
youtube-downloader/
├── play.py
├── requirements.txt
├── README.md
└── LICENSE
```

------------------------------------------------------------------------

## ⚠️ Disclaimer

This project is intended for educational and personal use only. Please
respect YouTube's Terms of Service and applicable copyright laws.

------------------------------------------------------------------------

## 📄 License

MIT License
