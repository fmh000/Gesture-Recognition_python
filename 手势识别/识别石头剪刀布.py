#识别石头、剪刀、布
import cv2

def detect(image):
    #1是彩色模式  0是灰色模式 默认是1
    image1 = cv2.imread('images/cloth.jpg',1)
    image2 = cv2.imread('images/stone.jpg',1)
    image3 = cv2.imread('images/scissors.jpg',1)

    gray1 = cv2.cvtColor(image1, cv2.COLOR_BGR2GRAY)
    gray2 = cv2.cvtColor(image2, cv2.COLOR_BGR2GRAY)
    gray3 = cv2.cvtColor(image3, cv2.COLOR_BGR2GRAY)
    # 这一行是处理【用户输入的图片】，变量名是 image
    image_gray  = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    ret,binary1 = cv2.threshold(gray1,127,255,cv2.THRESH_BINARY)
    ret,binary2 = cv2.threshold(gray2,127,255,cv2.THRESH_BINARY)
    ret,binary3 = cv2.threshold(gray3,127,255,cv2.THRESH_BINARY)
    ret,binary_image = cv2.threshold(image_gray,127,255,cv2.THRESH_BINARY)

    #求轮廓
    contours1, h = cv2.findContours(binary1,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    contours2, h = cv2.findContours(binary2,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    contours3, h = cv2.findContours(binary3,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    contours_image, h = cv2.findContours(binary_image,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)

    cnt1 = contours1[0]
    cnt2 = contours2[0]
    cnt3 = contours3[0]
    cnt_image = contours_image[0]

    #差异度 用matchShapes来对比
    ret = []
    ret.append(cv2.matchShapes(cnt_image,cnt1,1,0.0))#和布比
    ret.append(cv2.matchShapes(cnt_image,cnt2,1,0.0))#石头
    ret.append(cv2.matchShapes(cnt_image,cnt3,1,0.0))#剪刀

    print(ret)
    print(min(ret))
    #找最像的 越小越像 最小的下标
    max_index = ret.index(min(ret))

    if max_index == 0:#如果最小值在下标为0的地方
        r = 'cloth'
    elif max_index == 1:
        r = 'stone'
    else:
        r = 'scissors'
    return r

t1 = cv2.imread('images/test1.jpg')
t2 = cv2.imread('images/test2.jpg')
t3 = cv2.imread('images/test3.jpg')

position = (0,60)
font = cv2.FONT_HERSHEY_SIMPLEX
fontScale = 2
color = (255,255,255)
thickness = 3

#cv2.putText(图片, 文字, 位置, 字体, 大小, 颜色, 粗细)
cv2.putText(t1,detect(t1),position,font,fontScale,color,thickness)
cv2.putText(t2,detect(t2),position,font,fontScale,color,thickness)
cv2.putText(t3,detect(t3),position,font,fontScale,color,thickness)

cv2.imshow('test1',t1)
cv2.imshow('test2',t2)
cv2.imshow('test3',t3)

cv2.waitKey()
cv2.destroyAllWindows()
