from ultralytics import YOLO
import cv2
import math
import numpy as np

def draw_pet(detecting_pose, frame_count):
    """Crea una imagen con la mascota virtual según el estado de detección"""

    # Crear canvas para la mascota (300x400 pixels)
    pet_canvas = np.ones((400, 300, 3), dtype=np.uint8) * 245  # Fondo claro

    # Posición central de la mascota
    x = 150
    y = 150

    # Animación de rebote
    bounce = int(abs(math.sin(frame_count * 0.1)) * 15)
    pet_y = y - bounce

    # Color según el estado
    if detecting_pose:
        body_color = (100, 255, 100)  # Verde (detectando)
        border_color = (50, 200, 50)
    else:
        body_color = (180, 180, 180)  # Gris (no detectando)
        border_color = (120, 120, 120)

    # Cuerpo (círculo grande)
    cv2.circle(pet_canvas, (x, pet_y), 50, body_color, -1)
    cv2.circle(pet_canvas, (x, pet_y), 50, border_color, 4)

    # Orejas
    ear_offset = 35
    cv2.circle(pet_canvas, (x - ear_offset, pet_y - 45), 18, body_color, -1)
    cv2.circle(pet_canvas, (x + ear_offset, pet_y - 45), 18, body_color, -1)
    cv2.circle(pet_canvas, (x - ear_offset, pet_y - 45), 18, border_color, 2)
    cv2.circle(pet_canvas, (x + ear_offset, pet_y - 45), 18, border_color, 2)

    # Ojos (parpadeo y expresión)
    blink = frame_count % 100 < 5

    if detecting_pose:
        # Ojos felices cuando detecta
        if not blink:
            # Ojos grandes y brillantes
            cv2.circle(pet_canvas, (x - 18, pet_y - 10), 10, (255, 255, 255), -1)
            cv2.circle(pet_canvas, (x + 18, pet_y - 10), 10, (255, 255, 255), -1)
            cv2.circle(pet_canvas, (x - 18, pet_y - 10), 7, (50, 50, 50), -1)
            cv2.circle(pet_canvas, (x + 18, pet_y - 10), 7, (50, 50, 50), -1)
            # Brillo
            cv2.circle(pet_canvas, (x - 15, pet_y - 13), 3, (255, 255, 255), -1)
            cv2.circle(pet_canvas, (x + 21, pet_y - 13), 3, (255, 255, 255), -1)
        else:
            cv2.line(pet_canvas, (x - 25, pet_y - 10), (x - 11, pet_y - 10), (50, 50, 50), 3)
            cv2.line(pet_canvas, (x + 11, pet_y - 10), (x + 25, pet_y - 10), (50, 50, 50), 3)

        # Boca muy feliz
        cv2.ellipse(pet_canvas, (x, pet_y + 15), (25, 15), 0, 0, 180, (50, 50, 50), 3)
        # Lengua
        cv2.ellipse(pet_canvas, (x, pet_y + 20), (10, 8), 0, 0, 180, (150, 100, 200), -1)

    else:
        # Ojos preocupados cuando no detecta
        if not blink:
            # Ojos tristes
            cv2.circle(pet_canvas, (x - 18, pet_y - 5), 8, (255, 255, 255), -1)
            cv2.circle(pet_canvas, (x + 18, pet_y - 5), 8, (255, 255, 255), -1)
            cv2.circle(pet_canvas, (x - 18, pet_y - 5), 5, (80, 80, 80), -1)
            cv2.circle(pet_canvas, (x + 18, pet_y - 5), 5, (80, 80, 80), -1)
            # Cejas preocupadas
            cv2.line(pet_canvas, (x - 25, pet_y - 18), (x - 11, pet_y - 15), (50, 50, 50), 2)
            cv2.line(pet_canvas, (x + 11, pet_y - 15), (x + 25, pet_y - 18), (50, 50, 50), 2)
        else:
            cv2.line(pet_canvas, (x - 25, pet_y - 5), (x - 11, pet_y - 5), (50, 50, 50), 2)
            cv2.line(pet_canvas, (x + 11, pet_y - 5), (x + 25, pet_y - 5), (50, 50, 50), 2)

        # Boca triste
        cv2.ellipse(pet_canvas, (x, pet_y + 25), (20, 12), 0, 180, 360, (50, 50, 50), 3)

    # Mejillas
    if detecting_pose:
        cv2.circle(pet_canvas, (x - 38, pet_y + 10), 10, (180, 120, 255), -1)
        cv2.circle(pet_canvas, (x + 38, pet_y + 10), 10, (180, 120, 255), -1)

    # Patitas
    paw_y = pet_y + 50
    cv2.circle(pet_canvas, (x - 25, paw_y), 12, body_color, -1)
    cv2.circle(pet_canvas, (x + 25, paw_y), 12, body_color, -1)
    cv2.circle(pet_canvas, (x - 25, paw_y), 12, border_color, 2)
    cv2.circle(pet_canvas, (x + 25, paw_y), 12, border_color, 2)

    # Mensaje de estado
    if detecting_pose:
        message = "Postura detectada!"
        color = (0, 200, 0)
        icon = "^_^"
    else:
        message = "Buscando..."
        color = (100, 100, 100)
        icon = "o_o"

    # Bocadillo de texto
    bubble_y = pet_y + 90
    bubble_width = 220
    bubble_height = 80
    bubble_x = x - bubble_width // 2

    # Sombra del bocadillo
    cv2.rectangle(pet_canvas, (bubble_x + 3, bubble_y + 3),
                  (bubble_x + bubble_width + 3, bubble_y + bubble_height + 3),
                  (200, 200, 200), -1)

    # Bocadillo blanco
    cv2.rectangle(pet_canvas, (bubble_x, bubble_y),
                  (bubble_x + bubble_width, bubble_y + bubble_height),
                  (255, 255, 255), -1)
    cv2.rectangle(pet_canvas, (bubble_x, bubble_y),
                  (bubble_x + bubble_width, bubble_y + bubble_height),
                  (50, 50, 50), 2)

    # Pico del bocadillo
    triangle_pts = np.array([[x - 10, bubble_y], [x, pet_y + 60], [x + 10, bubble_y]], np.int32)
    cv2.fillPoly(pet_canvas, [triangle_pts], (255, 255, 255))
    cv2.polylines(pet_canvas, [triangle_pts], True, (50, 50, 50), 2)

    # Texto en el bocadillo
    cv2.putText(pet_canvas, message, (bubble_x + 15, bubble_y + 35),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
    cv2.putText(pet_canvas, icon, (bubble_x + 85, bubble_y + 65),
                cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)

    return pet_canvas


# Load the pretrained model
model = YOLO("yolo26n-pose.pt")

# Open webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: No se pudo abrir la cámara web")
    exit()

print("Presiona 'q' en cualquier ventana para salir")
print("Modelo cargado: yolo26n-pose.pt (preentrenado)")
print("¡Tu mascota virtual te acompaña en una ventana separada!")

frame_count = 0

# Posicionar ventanas
cv2.namedWindow("YOLO Pose Detection - Webcam")
cv2.namedWindow("Mascota Virtual")
cv2.moveWindow("Mascota Virtual", 50, 50)

while True:
    # Read frame from webcam
    ret, frame = cap.read()

    if not ret:
        print("Error: No se pudo leer el frame de la cámara")
        break

    # Run pose estimation on the frame
    results = model(frame, conf=0.3, iou=0.5, max_det=10, verbose=False)

    # Check if any pose was detected
    detecting_pose = len(results[0].boxes) > 0

    # Visualize the results on the frame
    annotated_frame = results[0].plot()

    # Create pet window
    pet_image = draw_pet(detecting_pose, frame_count)

    # Display both windows
    cv2.imshow("YOLO Pose Detection - Webcam", annotated_frame)
    cv2.imshow("Mascota Virtual", pet_image)

    frame_count += 1

    # Break loop if 'q' is pressed in any window
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()
