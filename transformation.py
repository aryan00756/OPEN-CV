import cv2 as cv
import numpy as np


img = cv.imread("photos/dog.webp")  # reading img 

cv.imshow('dog', img)   # show img


# 1 .Translation

def tarnslate(img , x ,y ):
    transMat = np.float32([[1,0,x],[0,1,y]])  # translation
    dimensions = (img.shape[1],img.shape[0])
    return cv.warpAffine(img,transMat,dimensions)


# -x --> left 
# +x --> right 
# -y --> up
# +y --> down 

tarnslated = tarnslate(img , 100 ,100)
cv.imshow("translated",tarnslated)



# 2. rotation 

def rotate(img , angle , rotpoint = None):
    (h, w) = img.shape[:2]    # for getting dimensions 

    if rotpoint is None:
        rotpoint = (w//2,h//2)      # for getting centre 

    rotmat = cv.getRotationMatrix2D(rotpoint , angle , 1.0)
    dimensions = (w,h)

    return cv.warpAffine(img, rotmat ,dimensions)


rotated = rotate(img,45)
cv.imshow("rotated",rotated)




# 3. resizing 

resized_cubic = cv.resize(img, (500 , 500) , interpolation=cv.INTER_CUBIC)   # best for srinking img 
resized_area = cv.resize(img, (500 , 500) , interpolation=cv.INTER_AREA)    # best for inlarging img 


cv.imshow("resized_cubic",resized_cubic)
cv.imshow("resized_area",resized_area)



# 4. flipping 

flip = cv.flip(img,-1)

cv.imshow("flip",flip)


# 0 ---> fliping vertically 
# 1 --->  fliping horizontally
# -1 ---> flipping horizontally and vertically




# cropping 

cropped = img[200:400 ,300 :400]
cv.imshow("cropped",cropped)


cv.waitKey(0)  # img frame wait   --time (ms) 
