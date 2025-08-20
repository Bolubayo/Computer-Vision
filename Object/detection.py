import numpy as np
import cv2

img =cv2.imread('../assets/soccer_practice.jpg')
template = cv2.imread('../assets/ball.PNG', 0)
# img =cv2.resize(cv2.imread('../assets/soccer_practice.jpg', 0), (0, 0), fx=0.9, fy=0.9)
# template = cv2.resize(cv2.imread('../assets/shoe.PNG', 0), (0, 0), fx=0.8, fy=0.8)
h, w = template.shape

methods = [cv2.TM_CCOEFF, cv2.TM_CCOEFF_NORMED, cv2.TM_CCORR,
           cv2.TM_CCORR_NORMED, cv2.TM_SQDIFF, cv2.TM_SQDIFF_NORMED]

for method in methods:
    img2 = img.copy()

    # Convert to grayscale only if needed
    if len(img2.shape) == 3:
        img_gray = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)
    else:
        img_gray = img2

    result = cv2.matchTemplate(img_gray, template, method)
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

    if method in [cv2.TM_SQDIFF, cv2.TM_SQDIFF_NORMED]:
        location = min_loc
    else:
        location = max_loc

    bottom_right = (location[0] + w, location[1] + h)
    cv2.rectangle(img2, location, bottom_right, (0, 255, 0), 3)
    cv2.imshow(f'Match - Method {method}', img2)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
