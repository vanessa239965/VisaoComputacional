import cv2

# Carregar imagem
img = cv2.imread("Para.png")

# Exibir imagem em uma janela
cv2.imshow("Bandeira do Para", img)

# Espera até pressionar uma tecla
cv2.waitKey(0)
cv2.destroyAllWindows()