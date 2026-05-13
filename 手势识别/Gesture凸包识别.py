"""
手势的类型
1. 用手势来表示数值（0-9）
2. 特定含义的手势：石头、剪刀、布
3. 根据手势做一些动作：前进、后退、跳跃等
4. ok、cancel

课程主要识别0-5的数字

基本原理：通过手势图像中的凹陷区域（凸缺陷）的个数识别数字
通过凸缺陷可以识别2到5，共4个数字，但是0和1无法识别，因为他们的凹陷区域个数都为0

0和1就需要使用凸包进行识别

凸包：每一处都是凸的，连接凸包内的任意两点的直线都在凸包内

hull = cv2.convexHull(points,  [clockwise[,returnPoints]])

points:轮廓的坐标集合
clockwise:boolean类型，True:Hull中的点按顺时针排列，False：HUll中的点按逆时针排列
returnPoints:boolean, True: Hull是凸包顶点的坐标值，Flase:Hull是凸包顶点的索引

ps:轮廓点集合包含凸包点的集合

"""

import cv2
hand = cv2.imread('images/hand.bmp')
cv2.imshow('hand',hand)

#提取轮廓
gary = cv2.cvtColor(hand,cv2.COLOR_BGR2GRAY)
    #二值化处理后的黑白图像存为binary
ret,binary = cv2.threshold(gary,127,255,cv2.THRESH_BINARY)
    #轮廓检测 cv2.CHAIN_APPROX_SIMPLE只保留轮廓的关键点，去掉冗余点
contours, hierarchy = cv2.findContours(binary, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)


#寻找凸包
#计算第一个轮廓的凸包 cv2.convexHull是凸包计算函数 contours是所有轮廓列表
hull = cv2.convexHull(contours[0])

#绘制凸包
#[hull]代表要画的凸包
cv2.polylines(hand,[hull],True,(0,255,0),2)

cv2.imshow('result',hand)
cv2.waitKey()
cv2.destroyAllWindows()






