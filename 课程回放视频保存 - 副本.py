import requests
urls = "http://video.com/movie.mp4"
headerss = {
"user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36"
}
response = requests.get(url=urls, headers=headerss)
with open('movie.mp4', 'wb') as f:
    f.write(response.content)
    print('下载完成')

