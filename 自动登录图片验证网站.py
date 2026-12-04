import time
import os
from DrissionPage import ChromiumPage
from tools.chaojiying import Chaojiying_Client
page = ChromiumPage()
page.get('https://www.gushiwen.cn/user/login.aspx?tab=account&from=')
time.sleep(1)
img = page.ele('#imgCode')
img.get_screenshot('yzm12.png')
chaojiying = Chaojiying_Client('2026111813hoovid','8yf3wvr3','96001')
with open('yzm12.png','rb') as f:
    result = chaojiying.PostPic(f.read(),1004)
yzm = result['pic_str']
print(yzm)
zhanghao = page.ele('#email')
mima = page.ele('#pwd')
code = page.ele('#code')
# 先清除一下之前的记录。
zhanghao.clear()
zhanghao.input("18120012928")
mima.input('qq1234')
code.input(yzm)
login = page.ele('xpath://button[@class="ln-btn-submit is-ready"]')
login.click()
