import cv2
import numpy as np
import glob
from sklearn.model_selection import train_test_split

train_data_dir = "c:/Users/tener/Downloads/p/data_set/train*" 
test_data_dir = "c:/Users/tener/Downloads/p/data_set/test*"     

# Define las emociones
emotions = ["sad", "neutral", "happy", "angry"]

#data_train = []
#labels_train = []
#data_test = []
#labels_test = []

for emotion in emotions:
    image_files_train = glob.glob(f"{train_data_dir}/{emotion}/*.png")
            
    print(f"Tamaño del conjunto de prueba: {emotion}")
        

           

    for image_file in image_files_train:
        image = cv2.imread(image_file, cv2.IMREAD_GRAYSCALE)



    if image is not None:
          image = cv2.resize(image, (48, 48))
      #    data_train.append(image)
       #   labels_train.append(emotions.index(emotion))  

for emotion in emotions:
    image_files_test = glob.glob(f"{test_data_dir}/{emotion}/*.png")



    for image_file in image_files_test:
        image = cv2.imread(image_file, cv2.IMREAD_GRAYSCALE)
        if image is not None:
            image = cv2.resize(image, (48, 48))
      #      data_test.append(image)
    #     labels_test.append(emotions.index(emotion))  

#data_train = np.array(data_train)
#labels_train = np.array(labels_train)
#data_test = np.array(data_test)
#labels_test = np.array(labels_test)

# Imprime el tamaño de los conjuntos de entrenamiento y prueba
#print(f"Tamaño del conjunto de entrenamiento: {data_train.shape[0]}")
#print(f"Tamaño del conjunto de prueba: {data_test.shape[0]}")
