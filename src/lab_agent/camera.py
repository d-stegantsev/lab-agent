import cv2
import numpy


def get_center_coordinates(frame: numpy.ndarray) -> tuple[int, int]:
    height, width = frame.shape[:2]
    center_y, center_x = height // 2, width // 2
    return center_y, center_x


def get_region_coordinates(
        frame: numpy.ndarray,
        region_size: int= 100
) -> tuple[int, int, int, int]:

    if not 1 <= region_size <= min(frame.shape[:2]):
        raise ValueError("Invalid region size")

    center_y, center_x = get_center_coordinates(frame)
    half_size = region_size // 2
    y1, x1 = center_y - half_size, center_x - half_size
    y2, x2 = region_size + y1, region_size + x1

    return y1, y2, x1, x2


def pixel_inspector(frame: numpy.ndarray) -> numpy.ndarray:
    pixel_color = frame[get_center_coordinates(frame)]
    return pixel_color


def region_inspector(frame: numpy.ndarray, region_size: int = 100) -> numpy.ndarray:
    y1, y2, x1, x2 = get_region_coordinates(frame, region_size)
    cropped_frame = frame[y1:y2, x1:x2]
    region_color = numpy.mean(cropped_frame, axis=(0, 1))
    return region_color


def start_camera() -> None:
    # Open the default webcam (0)
    cap = cv2.VideoCapture(0, cv2.CAP_V4L2)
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

            key = cv2.waitKey(1) # Process keyboard input

            # quit
            if key == ord('q'):
                print(
                    "Q pressed, exiting ..."
                )
                break

            # pixel_inspector key
            elif key == ord('c'):
                blue, green, red = pixel_inspector(frame)
                print(
                    f"Blue: {blue}\n"
                    f"Green: {green}\n"
                    f"Red: {red}"
                )

            # region_inspector key
            elif key == ord('r'):
                blue, green, red = region_inspector(frame)
                print(
                    f"Average Blue: {blue}\n"
                    f"Average Green: {green}\n"
                    f"Average Red: {red}"
                )
    except Exception as e:
        print(f"Error: {e}")

    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    start_camera()