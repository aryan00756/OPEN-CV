import cv2 as cv

img = cv.imread("photos/dog.webp")  # reading img 

cv.imshow('dog', img)   # show img

gray = cv.cvtColor(img , cv.COLOR_BGR2GRAY)
cv.imshow("Gray",gray)


# simple thresholding 

threshold , thresh = cv.threshold(gray ,150 , 255 , cv.THRESH_BINARY)
cv.imshow("simple thresholded",thresh)

threshold , thresh_inv = cv.threshold(gray ,150 , 255 , cv.THRESH_BINARY_INV)
cv.imshow("simple thresholded inverse",thresh_inv)


# Adoptive thresholding 

adaptive_thresh = cv.adaptiveThreshold(gray , 255 , cv.ADAPTIVE_THRESH_MEAN_C , cv.THRESH_BINARY_INV , 11 , 3)
cv.imshow("adaptive thresholding " , adaptive_thresh)

cv.waitKey(0)  # img frame wait   --time (ms) 