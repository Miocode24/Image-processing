import cv2 as cv
import numpy as np
img=cv.imread('grayscale.jpg',0)
cv.imshow('img',img)
histogram=np.bincount(img.flatten(), minlength=256)
sum=np.sum(histogram)
pdf=histogram/sum
cdf=np.cumsum(pdf)
histogram_map=np.round(cdf*255).astype('uint8')

img_list = list(img.flatten())
eq_img_list = [histogram_map[p] for p in img_list]
eq_img_array = np.reshape(eq_img_list, img.shape)

cv.imshow('histogram',eq_img_array)
cv.waitKey()
