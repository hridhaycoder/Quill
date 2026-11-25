import cv2

cam = cv2.VideoCapture(0)

while cam.isOpened():
    ret, frame = cam.read()
    if not ret:
        break

    cv2.imshow("Picture",frame)
    key = cv2.waitKey(1) & 0XFF

    if key == ord("s"):
        print(frame)
        cv2.imwrite("photo.jpg",frame)
    elif key == ord("q"):
        break

cam.release()
cv2.destroyAllWindows()
