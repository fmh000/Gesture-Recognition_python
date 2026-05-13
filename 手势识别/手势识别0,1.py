#手势识别：利用面积比识别手势0和1
"""
0和1的差别
1. 0：凸包和轮廓基本一致 1：凸包和轮廓差别较大
2. 0：凸包的面积略大于轮廓的面积 1：凸包的面积和轮廓的面积差异较大

step1：求0和1的轮廓面积（areac）和凸包面积（areah）
step2：得到0的areac/arech   和1的
if areac/arech > 0.9:
    print('数字0')
else:
print("数字1")

areah = arech + 凸缺陷的面积
"""

import cv2

def detect_zero_one(image):
    # 计算轮廓的面积
    #灰度
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    contours , h = cv2.findContours(gray,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)

    #从所有轮廓中找到最大的轮廓，作为手势轮廓
    #contourArea计算轮廓的面积
    cnt = max(contours, key = lambda x:cv2.contourArea(x))

    #获取轮廓的面积
    cnt_area  = cv2.contourArea(cnt)


    #获取凸包
    hull = cv2.convexHull(cnt)
    #计算凸包的面积
    hull_area = cv2.contourArea(hull)

    area_ratio = cnt_area / hull_area
    print(area_ratio)
    if area_ratio >0.88:
        result = '0'
    else:
        result = '1'
    return result

#读取0和1的手势图像
image1 = cv2.imread('images/zero.jpg')
image2 = cv2.imread('images/one.jpg')

#开始识别
text1 = detect_zero_one(image1)
text2 = detect_zero_one(image2)

position = (0,80)
font = cv2.FONT_HERSHEY_SIMPLEX
fontScale = 2
color = (0,0,255)
thickness  = 3
cv2.putText(image1,text1,position,font,fontScale,color,thickness)
cv2.putText(image2,text2,position,font,fontScale,color,thickness)

cv2.imshow('image1',image1)
cv2.imshow('image2',image2)

cv2.waitKey()
cv2.destroyAllWindows()

