import os
import cv2
import numpy


def central_pixel(frame):
    height, width = frame.shape[:2]
    center_y, center_x = height // 2, width // 2
    return center_y, center_x


def pixel_inspector(frame):
    pixel_color = frame[central_pixel(frame)]
    return pixel_color


def region_inspector(frame):
    center_y, center_x = central_pixel(frame)
    y1, y2 = center_y - 50, center_y + 50
    x1, x2 = center_x - 50, center_x + 50
    cropped_frame = frame[y1:y2, x1:x2]
    cv2.imwrite("cropped_frame.png", cropped_frame)
    array = cv2.imread("cropped_frame.png", cv2.IMREAD_COLOR)
    os.remove("cropped_frame.png")
    print(array)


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

            if first_frame == True:
                print("Frame shape:", frame.shape)
                first_frame = False

            cv2.imshow("Captured Frame", frame)

            key = cv2.waitKey(1) # Wait for a key press to close the window

            if key == ord('q'):
                print(
                    "Q pressed, exiting ..."
                )
                break

            if key == ord('c'):
                blue, green, red = pixel_inspector(frame)
                print(
                    f"Blue: {blue}\nGreen: {green}\nRed: {red}"
                )

            if key == ord('r'):
                region_inspector(frame)


    except Exception as e:
        print(f"Error: {e}")

    finally:
        cv2.destroyAllWindows()
        cap.release()


if __name__ == "__main__":
    start_camera()