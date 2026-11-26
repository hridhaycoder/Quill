import cv2


cam = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)


cam.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)

while cam.isOpened():
    ret, frame = cam.read()
    if not ret:
        break
    
    cv2.imshow("Picture", frame)
    key = cv2.waitKey(1) & 0xFF
    
    if key == ord("s"):
        cv2.imwrite("photo.jpg", frame)
    elif key == ord("q"):
        break

cam.release()
cv2.destroyAllWindows()
