import cv2


def pixel_inspector(frame):
    height, width = frame.shape[:2]
    pixel_color = frame[height // 2, width // 2]
    return pixel_color


def start_camera():
    # Open the default webcam (1)
    cap = cv2.VideoCapture(1)
    first_frame = True

    try:
        if not cap.isOpened():
            print("Error: Could not access the webcam.")
            return

        while True:
            ret, frame = cap.read()

            if not ret:
                print("Error: No stream.")
                break

            if first_frame:
                print("Frame shape:", frame.shape)
                first_frame = False

            cv2.imshow("Captured Frame", frame)

            key = cv2.waitKey(1) # Wait for a key press to close the window

            if key == ord('q'):
                print("Q pressed, exiting ...")
                break

            if key == ord('c'):
                blue, green, red = pixel_inspector(frame)
                print(
                    f"Blue: {blue}\nGreen: {green}\nRed: {red}"
                )


    except Exception as e:
        print(f"Error: {e}")

    finally:
        cv2.destroyAllWindows()
        cap.release()


if __name__ == "__main__":
    start_camera()