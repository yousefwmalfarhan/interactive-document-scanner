import cv2 
import numpy as np 

img = cv2.imread("test_img.jpeg")
img = cv2.resize(img, (800, 800))

# Initial corner points (rough guess)

points = [
    [100, 100], # Top left
    [img.shape[1] - 100, 100], # Top Right
    [img.shape[1] - 100, img.shape[0] - 100], # Bottom Right 
    [100, img.shape[0] - 100] # Bottom Left
]

selected_point = None
radius = 10 

def mouse_handler(event, x, y, flags, param): 
    global selected_point, points

    if event == cv2.EVENT_LBUTTONDOWN: 
        for i, (px, py) in enumerate(points): 
            if abs(x - px) < radius and abs(y - py) < radius: 
                selected_point = i 

    elif event == cv2.EVENT_MOUSEMOVE: 
        if selected_point is not None: 
            points[selected_point] = [x, y]
    
    elif event == cv2.EVENT_LBUTTONUP: 
        selected_point = None

cv2.namedWindow("Interactive Scanner")
cv2.setMouseCallback("Interactive Scanner", mouse_handler)

W, H = 600, 800

while True: 
    display = img.copy()

    # Draw lines between points: 
    for i in range(4): 
        cv2.line(
            display, 
            tuple(points[i]),
            tuple(points[(i+1) % 4]),
            (0, 255, 0), 
            2
        )
    
    # Draw corner points: 
    for x, y in points: 
        cv2.circle(display, (x, y), 8, (0, 0, 255), -1)

    cv2.imshow("Interactive Scanner", display)

    key = cv2.waitKey(1)
    if key == ord("q"):
        break

    if key == ord("s"):
        src = np.float32(points)

        dst = np.float32([
            [0, 0],
            [W, 0], 
            [W, H],
            [0, H]
        ])

        matrix = cv2.getPerspectiveTransform(src, dst)
        warped = cv2.warpPerspective(img, matrix, (W, H)) 

        cv2.imshow("Scanned Image", warped)

        cv2.imwrite("scanned.jpg", warped)
        print("Scanned image saved as scanned.jpg")

cv2.destroyAllWindows() 