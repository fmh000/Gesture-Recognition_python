"""
用四个值表示凸缺陷
1.起点
2.终点
3.轮廓上距离凸包最远的点
4.最远点到凸包的近似距离

cv2.convexityDefects(contour,convexhull)
contour:轮廓
convexhull:凸包

"""

import cv2
hand = cv2.imread('images/hand.bmp')
cv2.imshow('hand',hand)

#提取轮廓
gray = cv2.cvtColor(hand,cv2.COLOR_BGR2GRAY)
    #二值化处理后的黑白图像存为binary
ret,binary = cv2.threshold(gray,127,255,cv2.THRESH_BINARY)
    #轮廓检测 cv2.CHAIN_APPROX_SIMPLE只保留轮廓的关键点，去掉冗余点
contours, hierarchy = cv2.findContours(binary, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)

#计算凸包
cnt = contours[0]#找到第一个轮廓
#使用凸包计算函数计算cnt的凸包 returnPoints = False不返回坐标 返回索引
hull = cv2.convexHull(cnt,returnPoints = False)
#凸缺陷计算函数把所有表示凸缺陷的四个值存在defects里
defects = cv2.convexityDefects(cnt,hull)
print(defects)

#构造凸缺陷
#用循环拆包手指缝的四个值 shape里下标为0的数字就代表有多少个缺陷
for i in range(defects.shape[0]):
    s,e,f,d = defects[i,0]
    start = cnt[s][0]#找到坐标
    end = cnt[e][0]
    far = cnt[f][0]
    #图上画一条红线 连接开始到结束
    cv2.line(hand,start,end,[0,0,255],2)
    #在最深处画一个蓝色点
    cv2.circle(hand,far,5,[255,0,0],-1)
cv2.imshow('result',hand)
cv2.waitKey(0)
cv2.destroyAllWindows()


