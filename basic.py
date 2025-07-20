import cv2 as cv

img = cv.imread("photos/dog.webp")  # reading img 

cv.imshow('dog', img)   # show img



# 1. converting to grayscale 

gray = cv.cvtColor(img,cv.COLOR_BGR2GRAY)

cv.imshow("Gray", gray)




# 2. blur 

blur= cv.GaussianBlur(img ,(3,3) , cv.BORDER_DEFAULT)

cv.imshow("blur",blur)



# 3. edge cascade 

canny = cv.Canny(blur ,25 , 175)

cv.imshow("cannny edges " , canny)




# 4 . dilating the image 

dilated = cv.dilate(canny , (7,7) , iterations=3)
cv.imshow("dilated", dilated)




# 5. eroding (converting dilating image into edge cascade)

eroded = cv.erode(dilated ,(7,7) , iterations= 3)
cv.imshow("eroded", eroded)



# 6 . resize 

resized = cv.resize(img,(500,500), interpolation= cv.INTER_CUBIC)
cv.imshow("resized" , resized)



# 7. cropping 

cropped = img[50:200 , 200:400 ]

cv.imshow("cropped", cropped)




cv.waitKey(0)  # img frame wait   --time (ms) 