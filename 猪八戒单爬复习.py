from DrissionPage import ChromiumPage
import csv
import time
page = ChromiumPage()
bai = '软件开发'
page.get('https://www.zbj.com/')
page.ele('.j-header-kw').input(bai)
page.ele('xpath://button[@class="btn-search"]').click()
new_page = page.latest_tab
all = []
new_page.ele('xpath://div[@class="tabs"]/a[3]').click()
print(new_page.ele('xpath://div[@class="tabs"]/a[3]'))
for i in range(1, 3):
    new_page.wait(2)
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
        url = item.ele('xpath:./a/@href')
        all.append([title, price, classify, url, status, content])
        time.sleep(1)
page.quit()
with open('抓八戒软件.csv', 'w', newline='',encoding='utf-8') as f:
    cf = csv.writer(f)
    cf.writerow(['标题','价格','需求分类','任务描述','状态','详情链接'])
    cf.writerows(all)