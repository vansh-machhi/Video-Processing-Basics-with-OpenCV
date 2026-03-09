import cv2

# open video file
cap = cv2.VideoCapture("video.mp4")

while cap.isOpened():

    ret, frame = cap.read()

    if not ret:
        break

    # convert frame to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # show original video
    cv2.imshow("Original Video", frame)

    # show grayscale video
    cv2.imshow("Grayscale Video", gray)

    # press ESC to exit
    if cv2.waitKey(25) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()