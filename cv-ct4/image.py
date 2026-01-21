import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

M = 768
N = 1024

img = np.zeros((M, N), dtype=np.uint8)
cv.line(img, (0, 0), (N-1, M-1), 255)

# sử dụng cv vẽ 1 đường tròn có tâm trùng với tâm của ảnh, có bán kính là 100, màu trắng ,độ dày 2 pixel
cv.circle(img, (N//2, M//2), 300, 225, 2)


# plt.imshow(img, cmap='gray')
# plt.show()

# cv.imshow('image', img)
# if cv.waitKey(0) == ord('q'):
#     cv.destroyAllWindows()

# cv.line(img, (0, 0), (N-1, M-1), 255)

m = 50
n = 50
c = 3
cl_img = np.zeros((m, n, 3), dtype=np.uint8)
# cl_img[:,:,1] = 255 # kênh màu xanh lá
cl_img[:,:,2] = 255 # kênh màu đỏ
# cl_img[:,:,0] = 255 # kênh màu xanh dương

cv.imshow('color image', cl_img)
cv.waitKey(0)
cv.destroyAllWindows()