import requests
import re
from moviepy import VideoFileClip
import os
baiurl = 'https://www.bilibili.com/video/BV14VyezqEbb/?spm_id_from=333.788.comment.all.click&vd_source=b022c177513999c320d84ce753a7af86'
baiheaders = {
    "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36",
     "cookie":'''buvid3=42B848C6-FFB7-13DF-4E9A-5B6134E297F124804infoc; b_nut=1793024324; _uuid=35FAE1029-3CB1-D96D-4B36-DB3AA4106F6A723079infoc; CURRENT_QUALITY=0; buvid_fp=8a39c38774861ab506be3c2a5dfb6264; rpdid=|(J|k~kYukuR0J'u~mJ|kRJk~; user_site=CN; buvid4=ED5F8EF3-6BD9-646E-75A6-38353BC3E1A226243-026102622-o43Qw2s0hIPYfOj22x/aJg%3D%3D; DedeUserID=3493118531865057; DedeUserID__ckMd5=f1f8ebd9fc9f8866; default_sites=%5B%22CN%22%2C%22OVERSEAS%22%5D; bp_t_offset_3493118531865057=1267601301823291392; home_feed_column=4; browser_resolution=1200-509; bmg_af_switch=1; bmg_src_def_domain=i0.hdslb.com; bmg_af_sc={"none":{"on":1,"def":"i0.hdslb.com"},"sgp":{"on":1,"def":"i0-sgp.hdslb.com"}}; bili_ticket=eyJhbGciOiJIUzI1NiIsImtpZCI6InMwMyIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3OTU1NzE1NTksImlhdCI6MTc5NTMxMjI5OSwicGx0IjotMX0.pp7qwF1MJ0peZp19SZqugghsXfWcSwbaRwmhduCS5eY; bili_ticket_expires=1795571499; SESSDATA=aa7dfe42%2C1810864361%2C460a0%2Ab2CjBk6MZuyQej5ez8mwWIKGZk2-qSq63eWlTHTh8iVSUH17ekX-K4570BtiwFdNlDtbMSVk9hVVJTSDlPX25pQ1UwbnlxMVEwcVRXdHVCOFR5RkN6d0xvVjNvYjE3cEM1Qmd2eEtnTWpndVpCNTVUQWh2TFFBRkUtQXJyc3VhNVptR2ZrbDRKWmdnIIEC; bili_jct=0e38c478e50ee0aa732833f7b9f54c8f; sid=8g9ivr0r; CURRENT_FNVAL=4048; b_lsid=225A9738_1A200F71F8E''',
     "referer":"https://search.bilibili.com/all?keyword=%E9%9B%A8%E7%88%B1&from_source=websuggest_search&spm_id_from=333.1007&search_source=2"
     }
response = requests.get(url=baiurl,headers=baiheaders)
# print(response.text)
# 接下来如何把网址提取出来呢？
ge = r'"baseUrl":"(.+?)"'
urls = re.findall(ge,response.text)
# print(urls)
videourl = urls[0]
audiourl = urls[-1]
videofile = requests.get(url=videourl,headers=baiheaders)
with open('刘晓燕.mp4','wb') as f:
    print('正在下载视频文件......')
    f.write(videofile.content)

audiofile = requests.get(url=audiourl,headers=baiheaders)
with open('四级.mp3','wb') as f:
    print('正在下载音频文件......')
    f.write(audiofile.content)
video = VideoFileClip('刘晓燕.mp4')
video.write_videofile('刘晓燕四级选填.mp4',audio='四级.mp3')





