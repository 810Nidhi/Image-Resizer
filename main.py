import cv2

image = cv2.imread('example.jpg')

small = cv2.resize(image, (200, 200))
medium = cv2.resize(image, (400, 400))
large = cv2.resize(image, (600, 600))

cv2.imwrite('small.jpg', small)
cv2.imwrite('medium.jpg', medium)
cv2.imwrite('large.jpg', large)

# Show all images in different windows
cv2.imshow("Small Image", small)
cv2.imshow("Medium Image", medium)
cv2.imshow("Large Image", large)

# Wait once so all windows stay open together
cv2.waitKey(0)
cv2.destroyAllWindows()

print("Images resized and saved successfully.")
