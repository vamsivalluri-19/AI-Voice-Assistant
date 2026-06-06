from ultralytics import YOLO
import cv2


class ObjectDetector:

    def __init__(self):

        self.model = YOLO(
            "yolov8n.pt"
        )

    def detect(
        self,
        image_path
    ):

        results = self.model(
            image_path
        )

        detections = []

        for result in results:

            for box in result.boxes:

                class_id = int(
                    box.cls[0]
                )

                confidence = float(
                    box.conf[0]
                )

                detections.append({
                    "object":
                    self.model.names[
                        class_id
                    ],
                    "confidence":
                    round(
                        confidence,
                        2
                    )
                })

        return detections

    def detect_webcam(self):

        cap = cv2.VideoCapture(0)

        while True:

            ret, frame = cap.read()

            if not ret:
                break

            results = self.model(
                frame
            )

            annotated = (
                results[0].plot()
            )

            cv2.imshow(
                "Object Detection",
                annotated
            )

            if cv2.waitKey(1) == 27:
                break

        cap.release()

        cv2.destroyAllWindows()