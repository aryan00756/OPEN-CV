import cv2 as cv

img = cv.imread("photos/dog.webp")  # reading img 

cv.imshow('dog', img)   # show img

cv.waitKey(0)  # img frame wait   --time (ms) 



capture = cv.VideoCapture("videos/s.mp4")

while True:
    isTrue ,frame = capture.read()

    cv.imshow("video", frame)

    if cv.waitKey(20) & 0xFF==ord("d"):
        break

capture.release()

cv.destroyAllWindows()