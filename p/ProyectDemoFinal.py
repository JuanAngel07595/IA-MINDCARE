import os
import csv
from deepface import DeepFace
import cv2
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from PIL import Image, ImageTk
from datetime import datetime


employee_dir = "employees"
os.makedirs(employee_dir, exist_ok=True)
employee_id = 1
employee_folder = os.path.join(employee_dir, f"employee_{employee_id}")
os.makedirs(employee_folder, exist_ok=True)

img1_path = "c:/Users/tener/Downloads/p/test_img/WIN_20241029_22_08_47_Pro.jpg"
emotion_thresholds = {"sad": 65.0, "angry": 65.0}
emotion_totals = {"sad": 0.0, "angry": 0.0}
emotion_history = {"sad": [], "angry": []}  # Historial de emociones solo mantener solo ultimas 5 capturas

cap = cv2.VideoCapture(0)  




def capture_and_analyze():
    ret, frame = cap.read()
    date = datetime.now().time()

    if ret:
        copia_img_path = os.path.join(employee_folder, "copia_img.jpg")
        cv2.imwrite(copia_img_path, frame)

        model_name = "VGG-Face"
       
        try:
            resp = DeepFace.verify(img1_path=img1_path, img2_path=copia_img_path, model_name=model_name)
            verification_result.set(f"Verificación: {'Coincide' if resp['verified'] else 'No coincide'}")

            if resp["verified"]:
                obj = DeepFace.analyze(img_path=copia_img_path, actions=['emotion'])
                if isinstance(obj, list):
                    obj = obj[0]

                emotions = obj.get('emotion', {})
                if emotions:
                    emotion_text.set("\n".join([f"{emotion}: {score:.2f}" for emotion, score in emotions.items()]))

                    # Guarda lA FOTO
                    photo_num = len(os.listdir(employee_folder)) + 1
                    saved_photo_path = os.path.join(employee_folder, f"photo_{photo_num}.jpg")
                    cv2.imwrite(saved_photo_path, frame)

                    csv_file_path = os.path.join(employee_folder, 'emotions.csv')
                    with open(csv_file_path, mode='a', newline='') as csvfile:
                        writer = csv.writer(csvfile)
                        if os.stat(csv_file_path).st_size == 0:
                            writer.writerow(['employee_id', 'emotion', 'score','date'])

                        for emotion, score in emotions.items():
                            writer.writerow([employee_id, emotion, score,date])

                            if emotion in emotion_totals:
                                emotion_history[emotion].append(score)
                                if len(emotion_history[emotion]) > 5:
                                    emotion_history[emotion].pop(0)

                                emotion_totals[emotion] = sum(emotion_history[emotion]) / len(emotion_history[emotion])

                                progress_bars[emotion]['value'] = emotion_totals[emotion]
                                if emotion_totals[emotion] >= emotion_thresholds[emotion]:
                                    messagebox.showwarning(
                                        "Alerta de Emoción",
                                        f"** La emoción '{emotion}' ha alcanzado el umbral de emergencia **\nNotifique al psicologo de la empresa."
                                    )
                else:
                    emotion_text.set("No se encontraron emociones en el analisis.")
            else:
                os.remove(copia_img_path)
                verification_result.set("La imagen no coincide con la referencia.")
        except Exception as e:
            verification_result.set(f"Errores: {e}")
    else:
        messagebox.showerror("Error", "Error al capturar la imagen.")



def show_camera():


        rets, frame = cap.read()

        if rets:

          frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
          img = Image.fromarray(frame)
          imgtk = ImageTk.PhotoImage(image=img)

          label.imgtk = imgtk  
          label.configure(image=imgtk)

          label.after(10, show_camera)


active = False


def activeautophoto():

 global active 
 active = True
 verifyvarautophoto()

def desactiveautophoto():
   global active
   active = False  

   messagebox.showinfo("Monitoreo se pausó", "Se desactivó el monitoreo correctamente.")




  

def verifyvarautophoto():
    if active: 

        capture_and_analyze()#esto debido a que solo after ejecuta cada 5 minutos por ende optamos por ejecutarlo, luego progrmar after
        window.after(15000, verifyvarautophoto) #determinamos que hacer un after para programar cada 5 minutos una verificacion continua si es false o true

    











#Parte Gráfica tkinder
window = tk.Tk()
window.title("Análisis Emocional de Empleados")
window.geometry("1500x1600")
window.configure(bg="#6177d4") 

verification_result = tk.StringVar()
emotion_text = tk.StringVar()

tk.Label(window, text="¡Hazlo! el analisis Emocional de Empleados", font=("Arial", 16)).pack(pady=10)
tk.Label(window, text="Recomendaciones: Toma tu camaara a un buen nivel de luminosidad", font=("Arial", 10)).pack(pady=5)
tk.Button(window, text="Capturar y Analizar Imagen", command=activeautophoto).pack(pady=10)
tk.Button(window, text="Detener monitoreo de imagen", command=desactiveautophoto).pack(pady=10)




label = tk.Label(window, text="Cámara", font=("Arial", 16))
label.pack()

show_camera()



if cap.isOpened() == False:

     messagebox.showerror("Error", "No se pudo abrir la cámara")


 


tk.Label(window, textvariable=verification_result, font=("Arial", 12), fg="blue").pack(pady=10)
tk.Label(window, text="Emociones detectadas:", font=("Arial", 12)).pack()
tk.Label(window, textvariable=emotion_text, font=("Arial", 10), fg="green").pack(pady=5)


# Barras de progreso 
progress_bars = {}
for emotion in emotion_totals:
    tk.Label(window, text=f"{emotion.capitalize()} (umbral: {emotion_thresholds[emotion]})", font=("Arial", 10)).pack()
    bar = ttk.Progressbar(window, length=200, maximum=emotion_thresholds[emotion])
    bar.pack(pady=5)
    progress_bars[emotion] = bar

window.mainloop()
