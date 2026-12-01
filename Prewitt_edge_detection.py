prewitt_x=[[-1, 0 ,1],
          [-1, 0, 1],
          [-1, 0, 1]]
prewitt_y=[[-1, -1,-1],
          [0, 0, 0],
          [1, 1, 1]]

import cv2 as cv
import numpy as np
img=cv.imread("grayscale.jpg",0)
cv.imshow('img',img)
img=img.astype('float32')
height,width=np.shape(img)

prewitt_x_result=np.zeros((height,width))
prewitt_y_result=np.zeros((height,width))

for i in range(1, height-1):
    for j in range(1, width-1):
        val = img[i - 1][j - 1] * prewitt_x[0][0] + img[i - 1][j] * prewitt_x[0][1] + img[i - 1][j + 1] * prewitt_x[0][2] + \
              img[i][j - 1] * prewitt_x[1][0] + img[i][j] * prewitt_x[1][1] + img[i][j + 1] * prewitt_x[1][2] + img[i + 1][
                  j - 1] * prewitt_x[2][0] + img[i + 1][j] * prewitt_x[2][1] + img[i + 1][j + 1] * prewitt_x[2][2]
        prewitt_x_result[i][j] = val

        val = img[i - 1][j - 1] * prewitt_y[0][0] + img[i - 1][j] * prewitt_y[0][1] + img[i - 1][j + 1] * prewitt_y[0][2] + \
              img[i][j - 1] * prewitt_y[1][0] + img[i][j] * prewitt_y[1][1] + img[i][j + 1] * prewitt_y[1][2] + img[i + 1][
                  j - 1] * prewitt_y[2][0] + img[i + 1][j] * prewitt_y[2][1] + img[i + 1][j + 1] * prewitt_y[2][2]
        prewitt_y_result[i][j] = val

prewitt_result=np.sqrt(prewitt_x_result**2+prewitt_y_result**2)
prewitt_result=np.clip(prewitt_result,0,255).astype('uint8')


cv.imshow('sobel',prewitt_result)
cv.waitKey()
