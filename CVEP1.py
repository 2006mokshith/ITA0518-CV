import cv2

img = cv2.imread("image.jpg")

if img is None:
    print("Image not found")
else:
    r90 = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
    r180 = cv2.rotate(img, cv2.ROTATE_180)
    r270 = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

    cv2.imshow("Original", img)
    cv2.imshow("90 Degree", r90)
    cv2.imshow("180 Degree", r180)
    cv2.imshow("270 Degree", r270)

    cv2.imwrite("90.jpg", r90)
    cv2.imwrite("180.jpg", r180)
    cv2.imwrite("270.jpg", r270)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
