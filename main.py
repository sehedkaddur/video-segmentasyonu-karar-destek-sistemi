import cv2

video = cv2.VideoCapture("video.mp4")
fgbg = cv2.createBackgroundSubtractorMOG2()

while True:
    ret, frame = video.read()

    if not ret:
        break

    mask = fgbg.apply(frame)

    cv2.imshow("Video", frame)
    cv2.imshow("Segmentasyon", mask)

    if cv2.waitKey(30) & 0xFF == 27:
        break

video.release()
cv2.destroyAllWindows()
