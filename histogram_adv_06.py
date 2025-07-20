import cv2 as cv

img = cv.imread("photos/dog.webp")  # reading img 

cv.imshow('dog', img)   # show img

gray = cv.cvtColor(img , cv.COLOR_BGR2GRAY)
cv.imshow('gray', gray)

# Gray scale histogram


cv.waitKey(0)  # img frame wait   --time (ms) 