from tools.chaojiying import Chaojiying_Client
chaojiying = Chaojiying_Client('2026111813hoovid','8yf3wvr3','96001')
im = open('yzm11.png','rb').read()
result = chaojiying.PostPic(im,1004)
print(result)
print(result['pic_str'])