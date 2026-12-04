from DrissionPage import ChromiumPage
from serverchan_sdk import sc_send
import time
while True:
    page = ChromiumPage()
    url = 'https://item.jd.com/100359969926.html'
    page.get(url)
    iprice = 4500
    price = page.ele('xpath://span[@class="product-price--value"]').text
    pri = float(price)
    if pri < iprice:
        sc_send(
            # sendkey：在 https://sct.ftqq.com/ 登录后获取
            # 消息会推送到绑定的微信账号
            "SCT473049Tqil6NTD2wT61bs4kqqzgiEIp",
            # 推送消息的标题
            f"你关注的商品已降价",
            # 推送消息的描述信息，包含商品链接方便快速访问
            f"点击立即购买{url}"
        )
    else:
        print('价格高于理想价格，暂不购买')
        page.wait(4)
    page.quit()
time.sleep(1)
