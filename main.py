from PIL import Image
import cv2
import os
import time
import curses


ASCII_CHAR = " `.-':_,^=;><+!rc*/z?sLTv)J7(|Fi{C}fI31tlu[neoZ5Yxjya]2ESwqkP6h9d4VpOGbUAKXHm8RD#$Bg0MNWQ%&@"


def resize_Image(image, new_width, new_heigth):


    return  image.resize((new_width, new_heigth))

def gray(image):
    return image.convert("L")


def pixel_to_ascii(image):
    pixels = image.getdata()
    char = "".join([ASCII_CHAR[pixel * (len(ASCII_CHAR)-1) // 255] for pixel in pixels])
    return char

def frame_to_ascii(frame_image, new_width, new_heigth):

    resize_ing = resize_Image(frame_image, new_width, new_heigth)

    gray_img = gray(resize_ing)

    ascii_img = pixel_to_ascii(gray_img)

    pixel_count = len(ascii_img)
    ascii_image = "\n".join(ascii_img[i:(i + new_width)] for i in range(0, pixel_count, new_width))

    return ascii_image


def image_to_ascii(image_path, new_width=100):
    try:
        img = Image.open(image_path)
    except Exception as e:
        print("Ошибка, не открыось изображение")
        return None

    return frame_to_ascii(img, new_width)


def vid_play(stdscr, video_path):
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise ValueError(f"Ошибка: не удалось открыть видео: {video_path}")
    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_delay = 1/fps if fps > 0 else 0.033

    stdscr.nodelay(True)

    while True:
        key = stdscr.getch()
        if key == ord('q'):
            break

        frame_st_time = time.time()

        ret, frame = cap.read()
        if not ret:
            break

        heigth, width = stdscr.getmaxyx()

        heigth -= 1
        width -= 1

        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        pil_frame = Image.fromarray(frame_rgb)

        asp_coef = pil_frame.height / pil_frame.width
        new_heigth = int(width * asp_coef * 0.55)

        if new_heigth > heigth:
            new_heigth = heigth
            new_width = int(heigth/ (asp_coef * 0.55))
        else:
            new_width = width

        ascii_frame = frame_to_ascii(pil_frame, new_width, new_heigth)

        try:
            stdscr.erase()
            stdscr.addstr(0,0,ascii_frame)
            stdscr.refresh()

        except curses.error:
            pass

        processing_time = time.time() - frame_st_time
        sleep_time = max(0, frame_delay - processing_time)
        time.sleep(sleep_time)

    cap.release()


def vid_to_ascii(video_path):
    try:
        curses.wrapper(vid_play, video_path)
    except ValueError as e:
        print(e)
    except KeyboardInterrupt:
        print("\nВоспроизведение прервано пользователем.")



if __name__ == '__main__':
    vid_to_ascii('Test2.mp4')
    #  ascii_art = image_to_ascii('test_image.jpg')
  #  if ascii_art:
   #     print(ascii_art)