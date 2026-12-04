import os
from tools.chaojiying import Chaojiying_Client
from DrissionPage import ChromiumPage
from DrissionPage.common import Actions
page = ChromiumPage()
page.get('https://www.zhihu.com')
page.wait(3)
page.ele('.SignFlow-tab').click()
page.ele('xpath://input[@name="username"]').input('18120012928')
page.ele('xpath://input[@name="password"]').input('qq1234567')
page.ele('xpath://button[@type="submit"]').click()
bg_img = page.ele('.yidun_bg-img') #背景图片
bg_img.save(name='bgi.png',rename=False)
huakuai = page.ele('.yidun_jigsaw')
chaojiying = Chaojiying_Client('2026111813hoovid','8yf3wvr3','96001')
with open('bgi.png','rb') as f:
    result = chaojiying.PostPic(f.read(),9901)
    blank_x = result['pic_str'].split(',')[0]
    print(blank_x)
def drag_slider(drag_ele, blank_distance):
    offset_x = 10 if blank_distance < 150 else 8
    axis_x = blank_distance - offset_x
    print(f'计算得出的实际滑动距离: {axis_x}')
    page.wait(3)  # 等待验证码加载完成
    ac = Actions(page)
    drag_ele.hover()  # 鼠标悬停在滑块上
    ac.hold(drag_ele)  # 按下鼠标
    ac.move(axis_x, 0)  # 水平移动计算出的距离(只需要横向移动)
    ac.release(drag_ele)  # 松开鼠标
try:
    drag_slider(huakuai, int(blank_x))
    # 判断有没有登录成功
    page.ele('.Avatar AppHeader-profileAvatar css-d9tvwx', timeout=3).click()
except:
    print('出错了')



