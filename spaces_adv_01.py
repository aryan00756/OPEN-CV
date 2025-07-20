import cv2 as cv

img = cv.imread("photos/dog.webp")  # reading img 

cv.imshow('dog', img)   # show img


# BGR to grayscale 

gray = cv.cvtColor(img , cv.COLOR_BGR2GRAY)
cv.imshow("gray",gray)

# BGR to HSV

hsv = cv.cvtColor(img , cv.COLOR_BGR2HSV)
cv.imshow("hsv",hsv)

# BGR to L*a*b

lab = cv.cvtColor(img , cv.COLOR_BGR2LAB)
cv.imshow("lab",lab)

# BGR to RGB

rgb = cv.cvtColor(img , cv.COLOR_BGR2RGB)
cv.imshow("rgb",rgb)


# HSV to BGR 

hsv_bgr = cv.cvtColor(hsv , cv.COLOR_HSV2RGB)
cv.imshow("hsv to bgr ", hsv_bgr)

#lab to bgr 

lab_bgr = cv.cvtColor(lab , cv.COLOR_LAB2RGB)
cv.imshow("lab to bgr ", lab_bgr)



cv.waitKey(0)  # img frame wait   --time (ms) 
