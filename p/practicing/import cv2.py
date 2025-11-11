import cv2
import numpy as np

imagen = cv2.imread("imagenes/alegria_20.jpg")


cv2.waitKey(0)
cv2.destroyAllWindows()

imagen_gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
#cv2.imshow("Imagen gris", imagen_gris)
cv2.waitKey(0)
cv2.destroyAllWindows()


imagen_redim = cv2.resize(imagen, (300,300))
#cv2.imshow("Imagen redimensionada", imagen_redim)
cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.rectangle(imagen, (50,50),(200,200),(0,255,0),3)
#cv2.imshow("imagen rectangulo", imagen)
cv2.waitKey(0)
cv2.destroyAllWindows()


borde = cv2.Canny(imagen_gris, 100, 200)
##cv2.imshow("borde",borde)
cv2.waitKey(0)
cv2.destroyAllWindows


desenfoque = cv2.GaussianBlur(imagen, (15,15),0)
#cv2.imshow("img desenfoque Gaussiano", desenfoque)
cv2.waitKey(0)
cv2.destroyAllWindows



cap = cv2.VideoCapture(0) 
 

while True: 
    ret, frame = cap.read() 
    gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) 
#    cv2.imshow('Video en Gris', gris) 
 

    bordes = cv2.Canny(gris, 100, 200)
    
    alto, ancho = frame.shape[:2]
    cv2.rectangle(bordes, (int(ancho/4), int(alto/4)), (int(ancho*3/4), int(alto*3/4)), (255, 255, 255), 2) 
    cv2.imshow("video borde", bordes)    
    if cv2.waitKey(1) & 0xFF == ord('q'): 
        break 
 
cap.release() 
cv2.destroyAllWindows()
