import cv2
import logging
import time
import os

logging.basicConfig(level=logging.INFO)


def detect_faces(frame, face_cascade):
    """Detect faces and draw rectangles on them."""
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

    return frame, faces


def main():
    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)

    # Load face detection model
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )

    # Use sample.mp4 inside container (or webcam with 0)
    cap = cv2.VideoCapture("/app/sample.mp4")

    if not cap.isOpened():
        logging.error("ERROR: Could not open video source")
        exit(1)

    frame_count = 0  # ✅ Initialize counter

    while frame_count < 10:
        ret, frame = cap.read()
        if not ret:
            logging.warning("Dropped frame")
            break  # ✅ Stop if no more frames

        start_time = time.time()
        annotated_frame, faces = detect_faces(frame, face_cascade)
        inference_time = time.time() - start_time

        logging.info(
            f"Saved frame {frame_count} with {len(faces)} faces detected "
            f"in {inference_time:.3f} seconds"
        )

        output_path = os.path.join(output_dir, f"frame_{frame_count}.jpg")
        cv2.imwrite(output_path, annotated_frame)

        frame_count += 1

    cap.release()
    logging.info("Processing completed. Video released.")


if __name__ == "__main__":
    main()
