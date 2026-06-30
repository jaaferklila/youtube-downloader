import yt_dlp
import os

def download_playlists():
    playlist_urls = []
    print("Enter YouTube playlist URLs one by one (type 'done' when finished):")
    
    while True:
        url = input("Enter playlist URL: ").strip()
        if url.lower() == 'done':
            break
        if url:
            playlist_urls.append(url)

    if not playlist_urls:
        print("No playlists entered. Exiting.")
        return

    # yt-dlp options for playlists
    ydl_opts = {
        'format': 'bestvideo[height<=1080]+bestaudio/best[height<=1080]',
        'outtmpl': '%(playlist_title)s/%(autonumber)03d - %(title)s.%(ext)s',
        'merge_output_format': 'mp4',
        'sanitize_filename': True,
        'ignoreerrors': True,
        'concurrent_fragment_downloads': 5,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        for playlist_url in playlist_urls:
            print(f"\nDownloading playlist: {playlist_url}")
            try:
                ydl.download([playlist_url])
            except Exception as e:
                print(f"Error downloading playlist: {e}")


def download_single_videos():
    video_urls = []
    print("Enter YouTube video URLs one by one (type 'done' when finished):")
    
    while True:
        url = input("Enter video URL: ").strip()
        if url.lower() == 'done':
            break
        if url:
            video_urls.append(url)

    if not video_urls:
        print("No videos entered. Exiting.")
        return

    # yt-dlp options for single videos
    ydl_opts = {
        'format': 'bestvideo[height<=1080]+bestaudio/best[height<=1080]',
        'outtmpl': '%(title)s.%(ext)s',
        'merge_output_format': 'mp4',
        'sanitize_filename': True,
        'ignoreerrors': True,
        'concurrent_fragment_downloads': 5,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        for video_url in video_urls:
            print(f"\nDownloading video: {video_url}")
            try:
                ydl.download([video_url])
            except Exception as e:
                print(f"Error downloading video: {e}")


if __name__ == "__main__":
    print("==== YouTube Downloader ====")
    print("Choose what you want to download:")
    print("  - Type 'playlist' to download one or more YouTube playlists.")
    print("  - Type 'single' to download one or more individual YouTube videos.")

    choice = input("Enter your choice (playlist/single): ").strip().lower()

    


    if choice == "playlist":
        download_playlists()
    elif choice == "single":
        download_single_videos()
    else:
        print("Invalid choice. Please restart and enter 'playlist' or 'single'.")
