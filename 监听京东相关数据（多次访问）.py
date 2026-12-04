from DrissionPage import ChromiumPage
from serverchan_sdk import sc_send
import time
ideal_price = 4500
urls = [
    'https://item.jd.com/100402230242.html',
    'https://item.jd.com/100438471384.html',
    'https://item.jd.com/10237543813351.html'
]
page = ChromiumPage()
for url in urls:
    page.get(url)
    time.sleep(1)
    title = page.ele('xpath://span[@class="sku-title-name"]').text
    title = title[:10]
    price = page.ele('xpath://span[@class="product-price--value"]').text
    print(f'你关注的商品{title}的价格是{price}')
    if float(price) < ideal_price:
        print('低于理想价格，请立即入手')
        sc_send(
            "SCT473049Tqil6NTD2wT61bs4kqqzgiEIp",
            f"你关注的{title}已降价",
            f"点击立即购买{url}"
        )
    else:
        print('价格高于理想价格，暂不购买')
    page.wait(3)
page.quit()
