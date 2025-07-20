import cv2 as cv


def rescaleframe(frame , scale=0.5): # this method use in img , videos and live videos
    width = int(frame.shape[1]*scale)
    height = int(frame.shape[0]*scale)
    dimensions =  (width,height)

    return cv.resize(frame,dimensions, interpolation = cv.INTER_LINEAR)


def changeRes(width,height): # this method only use in live videos 
    capture.set(3,width)
    capture.set(4,height)




img = cv.imread("photos/dog.webp")  

resize_img = rescaleframe(img)
cv.imshow("resize",resize_img)
cv.imshow('dog', img)   





capture = cv.VideoCapture("videos/s.mp4")

while True:
    isTrue ,frame = capture.read()

    frame_resized= rescaleframe(frame)

    
    cv.imshow("video", frame_resized)

    if cv.waitKey(20) & 0xFF==ord("d"):
        break

cv.waitKey(0) 

capture.release()

cv.destroyAllWindows()