import cv2 as cv 
import numpy as np

blank = np.zeros((500,500,3),dtype="uint8")

cv.imshow('blank', blank) 



# 1 . paint the iimage a certain colour 

blank[200:300,300:400]= 0,0,255

cv.imshow('colour', blank) 



# 2. draw a rectangle

cv.rectangle(blank,(0,0),(250,500),(0,255,0),thickness=-1)

# cv.rectangle(blank,(0,0),(blank.shape[1]//2 , blank.shape[0]//2),(0,255,0),thickness=-1)

cv.imshow("rectangle",blank)



# 3. draw a circle 

cv.circle(blank,(blank.shape[1]//2 , blank.shape[0]//2),40,(0,0,225),thickness=-1)
cv.imshow('circle', blank)



# 4 . draw a line 

cv.line(blank , (100, 250) , (300,400) , (255,255,255) , thickness=3)
cv.imshow('line', blank)



# 5. write text 

cv.putText(blank , "hello" , (0,255) , cv.FONT_HERSHEY_SIMPLEX , 1.0 , (0,255,0) , 2)
cv.imshow('text', blank)



cv.waitKey(0)