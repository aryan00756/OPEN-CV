import cv2 as cv

img = cv.imread("photos/dog.webp")  # reading img 

cv.imshow('dog', img)   # show img

# averaging 

average = cv.blur(img ,(7,7) ,0)
cv.imshow("averaging blur ", average) 


# Gassian Blur 
gaussian = cv.GaussianBlur(img, (7,7), 0)
cv.imshow("Gaussian Blur ", gaussian)


# median blur 
median = cv.medianBlur(img , 7 )
cv.imshow("median blur" , median)

#bilateral blur
bilateral = cv.bilateralFilter(img , 5 , 15 , 15 )
cv.imshow("bilateral blur" , bilateral)


cv.waitKey(0)  