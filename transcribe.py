from langchain_ollama import ChatOllama
import cv2
import base64
import os
import time

VISION_MODEL = "gemma4:e4b"
MAX_EDGE = 1024
PADDING = 10

PROMPT = (
    "Transcibe only the handwritten or printed text on the note exactly as written. "
    "Mark unreadable parts as [illedgible]. Do not fix, add, or explain anything. "
    "Ignore everything that is not the note. Output only the text"


)

SUMMARY_MODEL = "gemma4:e4b"
TEXT_MODEL = "gemma4:e4b"



transcriber = ChatOllama(
    model=VISION_MODEL,
    reasoning=False
)

def catpure_frame():
    cam = cv2.VideoCapture(0)

    while cam.isOpened():
        ret, frame = cam.read()
        if not ret:
            break

        cv2.imshow("Picture",frame)
        key = cv2.waitKey(1) & 0XFF

        if key == ord("s"):
            cv2.imwrite("photo.jpg",frame)
        elif key == ord("q"):
            break

    cam.release()
    cv2.destroyAllWindows()
    cv2.waitKey(1)
    return frame

def select_region(image):
    points = []
    mouse = {"pos": None}

    def on_mouse(event, x, y, flags, param):
        if event == cv2.EVENT_LBUTTONDOWN:
            if len(points) >= 2:
                points.clear()
            points.append((x,y))
        elif event == cv2.EVENT_MOUSEMOVE:
            mouse["pos"] = (x,y)

    cv2.namedWindow("Select")
    cv2.setMouseCallback("Select",on_mouse)

    while True:
        display = image.copy()
        if len(points) == 1 and mouse["pos"] is not None:
            cv2.rectangle(display, points[0], mouse["pos"], (0, 255, 0), 2)
        elif len(points) == 2:
            cv2.rectangle(display, points[0], points[1], (0,255,0), 2)
        cv2.putText(display, "Click 2 corners | r: redo | Enter: confirm | q: cancel",
                    (10,30), cv2.FONT_HERSHEY_SIMPLEX ,0.7 ,(0, 255, 0), 2)
        cv2.imshow("Select",display)

        key = cv2.waitKey(20) & 0xFF
        if key == ord("r"):
            points.clear()
        elif key == ord("q"):
            cv2.destroyWindow("Select")
            cv2.waitKey(1)
            return None
        elif key in (13,ord("c")) and len(points) == 2:
            break

    cv2.destroyWindow("Select")
    cv2.waitKey(1)

    (x1,y1), (x2, y2) = points
    x1, x2 = sorted((x1,x2))
    y1, y2 = sorted((y1,y2))
        
    h,w = image.shape[:2]
    x1, y1 = max(0, x1- PADDING), max(0, y1-PADDING)
    x2, y2 = max(w, x2 + PADDING), min(h, y2 + PADDING)

    if x2 - x1 < 20 and y2 - y1 < 20:
        return None
    return image[y1:y2, x1:x2]

def resize_long_edge(img, max_edge=MAX_EDGE):
    h, w = img.shape[:2]
    scale = max_edge / max(h,w)
    if scale < 1:
        img = cv2.resize(img, (int(w * scale), int(h * scale)),
                         interpolation=cv2.INTER_AREA)
    return img

def to_base64(img):
    ok, buf = cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, 90])
    return base64.b64encode(buf).decode("utf-8")

def transcribe(image_b64):
    stream = transcriber.stream([
        {
            "role": "user",
            "content": [
                {"type": "text", "text": PROMPT},
                {"type": "image_url", "image_url": f"data:image/jpeg;base64,{image_b64}"},
            ],
        }
    ])

    transcript = ""
    for chunk in stream:
        print(chunk.content, end="", flush=True)
        transcript += chunk.content

    print()
    return transcript

def main():
    frame = catpure_frame()
    if frame is None:
        raise SystemExit("No photo taken")

    crop = select_region(frame)
    if crop is None:
        raise SystemExit("No region selected.")

    crop = resize_long_edge(crop)
    cv2.imwrite("debug_crop.jpg", crop)

    start = time.time()
    transcript = transcribe(to_base64(crop))
    print(f"\n Done in {time.time()-start:.1f}s")

    if os.path.exists('/Users/hridhay/Downloads/hack club/Quill/debug_crop.jpg'):
        os.remove('/Users/hridhay/Downloads/hack club/Quill/debug_crop.jpg')

    return transcript


