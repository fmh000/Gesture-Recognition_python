#计算图像的匹配度
"""
cv2.mathShapes是专门用来对比 [两个形状/轮廓长得像不像] 的函数。
retval = cv2.mathShapes(contour1,contour2,method,parameter)
contour1:第一个轮廓或灰度图像
contour2:第二个轮廓或灰度图像
method：比较两个对象的Hu距的方式
cv2.CONTOURS_MATCH_I1
cv2.CONTOURS_MATCH_I2
cv2.CONTOURS_MATCH_I3
parameter:暂时没用

"""

import cv2
number1 = cv2.imread('images/number1.jpg')
number2 = cv2.imread('images/number2.jpg')
number3 = cv2.imread('images/number3.jpg')

gray1 = cv2.cvtColor(number1, cv2.COLOR_BGR2GRAY)
gray2 = cv2.cvtColor(number2, cv2.COLOR_BGR2GRAY)
gray3 = cv2.cvtColor(number3, cv2.COLOR_BGR2GRAY)

ret,binary1 = cv2.threshold(gray1,127,255,cv2.THRESH_BINARY)
ret,binary2 = cv2.threshold(gray2,127,255,cv2.THRESH_BINARY)
ret,binary3 = cv2.threshold(gray3,127,255,cv2.THRESH_BINARY)

contours1, h = cv2.findContours(binary1,cv2.RETR_LIST,cv2.CHAIN_APPROX_SIMPLE)
contours2, h = cv2.findContours(binary2,cv2.RETR_LIST,cv2.CHAIN_APPROX_SIMPLE)
contours3, h = cv2.findContours(binary3,cv2.RETR_LIST,cv2.CHAIN_APPROX_SIMPLE)

cnt1 = contours1[0]#取第一个轮廓
cnt2 = contours2[0]
cnt3 = contours3[0]

ret1 = cv2.matchShapes(cnt1,cnt1,cv2.CONTOURS_MATCH_I1,0.0)
ret2 = cv2.matchShapes(cnt1,cnt2,cv2.CONTOURS_MATCH_I1,0.0)
ret3 = cv2.matchShapes(cnt1,cnt3,cv2.CONTOURS_MATCH_I1,0.0)

print('number1.shape',number1.shape)
print('number2.shape',number2.shape)
print('number3.shape',number3.shape)

print('cnt1,cnt1:',ret1)
print('cnt1,cnt2:',ret2)
print('cnt1,cnt3:',ret3)

cv2.imshow('original1',number1)
cv2.imshow('original2',number2)
cv2.imshow('original3',number3)


cv2.waitKey()
cv2.destroyAllWindows()



