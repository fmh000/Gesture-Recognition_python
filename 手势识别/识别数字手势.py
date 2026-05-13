#识别数字手势的完整代码
"""
2到5：通过凸缺陷个数确定
0到1：通过“轮廓面积/凸包面积”判断

步骤：
step1：读取数字手势图像
step2：转换为灰度图像
step3：找出手势轮廓
step4：计算轮廓面积
step5：获取轮廓凸包
step6：计算轮廓凸包的面积
step7：计算轮廓面积/凸包面积
step8：获取凸缺陷
step9：处理凸缺陷(计算手指之间的角度，比较角度和近似值)
step10：根据凸缺陷个数以及“轮廓面积/凸包面积”确定手势表示的数字

"""

import cv2
import math

#step1：读取数字手势图像
number_image = cv2.imread('images/five1.jpg')

#step2：转换为灰度图像
gray = cv2.cvtColor(number_image, cv2.COLOR_BGR2GRAY)

#step3：找出手势轮廓
contours,h = cv2.findContours(gray,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
cnt = max(contours, key = lambda x:cv2.contourArea(x))

#step4：计算轮廓面积
cnt_area = cv2.contourArea(cnt)

#step5：获取轮廓凸包
hull = cv2.convexHull(cnt)

#step6：计算轮廓凸包的面积
hull_area = cv2.contourArea(hull)

#step7：计算轮廓面积/凸包面积
area_ratio = cnt_area / hull_area
print(area_ratio)

#step8：获取凸缺陷
hull = cv2.convexHull(cnt,returnPoints = False)#以索引形式返回凸包
defects = cv2.convexityDefects(cnt,hull)

#step9：处理凸缺陷(计算手指之间的角度，比较角度和近似值)
n = 0 #凸缺陷的个数
for i in range(defects.shape[0]):
    s,e,f,d = defects[i,0]
    start = cnt[s][0]
    end  = cnt[e][0]
    far = cnt[f][0]
    #(x1,y1) (x2,y2)  sqrt((x1-x2)^2 + (y1-y2)^2)
    a = math.sqrt((end[0]-start[0])**2 + (end[1]-start[1])**2)
    b = math.sqrt((far[0]-start[0])**2 + (far[1]-start[1])**2)
    c = math.sqrt((end[0]-far[0])**2 + (end[1]-far[1])**2)
    #计算手指之间的夹角
    angle = math.acos((b ** 2 + c ** 2 - a ** 2)/(2 * b * c) ) * 57 #57 = 180/3.14

    if angle <= 80 and d > 10000:
        n +=1
        cv2.circle(number_image,far,3,[255,0,0],2)
    #绘制凸包
    cv2.line(number_image,start,end,[0,255,0],2)
result = ''

#step10：根据凸缺陷个数以及“轮廓面积/凸包面积”确定手势表示的数字
if n == 0:
    if area_ratio > 0.88:
        result = '0'
    else:
        result = '1'
elif n ==1:
    result = '2'
elif n ==2:
    result = '3'
elif n ==3:
    result = '4'
elif n ==4:
    result = '5'
else:
    result = "unknown"

position = (0,80)
font = cv2.FONT_HERSHEY_SIMPLEX
fontScale = 2
color = (0,0,255)
thickness  = 3
cv2.putText(number_image,result,position,font,fontScale,color,thickness)

cv2.imshow('number_image',number_image)

cv2.waitKey()
cv2.destroyAllWindows()



