from DrissionPage import ChromiumPage
import csv
import time
bais = "爬虫"
page = ChromiumPage()
page_count = 2
page.get('https://www.zbj.com/')
page.ele('.j-header-kw').input(bais)
page.ele('xpath://button[@class="btn-search"]').click()
page.wait(3)
new_page = page.latest_tab
all = []
new_page.ele('xpath://div[@class="tabs"]/a[3]').click()
# print(new_page.ele('xpath://div[@class="tabs"]/a[3]'))
for p in range(1,3):
#     这是获取几页的内容。
    new_page.wait(5)
    items = new_page.eles('.card-item-single')
    for item in items:
        title = item.ele('.task-names').text
        price = item.ele('.total-money').text
        classify = item.ele('.depict-refer').text
        content = item.ele('.contents-text').text
        try:
            status = item.ele('.status-box').text
        except:
            status = item.ele('.status-box orange').text
#         找到网址内容
        url = item.ele('xpath:./a/@href')
#         ./既往里面item原始的标签进入一层。
        all.append([title,price,classify,content,status,url])
time.sleep(1)
page.quit()
# 即退出浏览器。
# print(all)
with open('猪八戒.csv','w',newline='',encoding='utf-8') as f:
    cf=csv.writer(f)
    cf.writerow(['标题','价格','需求分类','任务描述','状态','详情链接'])
    cf.writerows(all)





