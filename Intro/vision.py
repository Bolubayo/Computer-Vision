import cv2
import random

img = cv2.imread('../assets/lady.jpg', -1)
# img = cv2.resize(img, (400, 400))
# img = cv2.resize(img, (0, 0), fx=0.5, fy=0.5)
# img = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
# img = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

# cv2.imwrite('assets/lady_rotated.jpg', img)


# cv2.imshow('Image', img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# print(img)
# print(img.shape)

# print(img[257][45:400])
# print(img[257][400])

# for i in range(100):
#     for j in range(img.shape[1]):
#         img[i][j] = [random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)]

tag = img[500:700, 600:900]
img[100:300, 650:950] = tag

cv2.imshow('image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()



