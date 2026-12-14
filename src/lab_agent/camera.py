import cv2
import numpy


def get_center_coordinates(frame):
    height, width = frame.shape[:2]
    center_y, center_x = height // 2, width // 2
    return center_y, center_x


def pixel_inspector(frame):
    pixel_color = frame[get_center_coordinates(frame)]
    return pixel_color


def region_size_calculator(frame, region_size= 200):
    if region_size > frame.shape[0] or region_size < 1:
        raise ValueError("Invalid region size")

    center_y, center_x = get_center_coordinates(frame)
    half_size = region_size // 2
    y1, y2 = center_y - half_size, center_y + half_size
    x1, x2 = center_x - half_size, center_x + half_size
    cropped_frame = frame[y1:y2, x1:x2]

    if region_size % 2 != 0:
        cropped_frame = frame[y1:(y2 + 1), x1:(x2 + 1)]
    return cropped_frame


def region_inspector(frame):
    # if region_size > frame.shape[0] or region_size < 1:
    #     raise ValueError("Invalid region size")
    #
    # center_y, center_x = get_center_coordinates(frame)
    # half_size = region_size // 2
    # y1, y2 = center_y - half_size, center_y + half_size
    # x1, x2 = center_x - half_size, center_x + half_size
    # cropped_frame = frame[y1:y2, x1:x2]
    #
    # if region_size % 2 != 0:
    #     cropped_frame = frame[y1:(y2 + 1), x1:(x2 + 1)]
    cropped_frame = region_size_calculator(frame)
    region_color = numpy.mean(cropped_frame, axis=(0, 1))
    return region_color


def start_camera():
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

            key = cv2.waitKey(1) # Wait for a key press to close the window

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