from langchain_ollama import ChatOllama
import cv2
import base64
import os



VISION_MODEL = "gemma4:e4b"
SUMMARY_MODEL = "gemma4:e4b"
TEXT_MODEL = "gemma4:e4b"



transcriber = ChatOllama(
    model=VISION_MODEL
)

memory = []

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

with open("photo.jpg", "rb") as f:
    image_b64 = base64.b64encode(f.read()).decode("utf-8")

stream = transcriber.stream([
    {
        "role": "user",
        "content": [
            {"type": "text", "text": "Transcribe the handwriting exactly. Mark unreadable parts as [illegible]. Do not fix, add, or explain anything. Output only the text."},
            {"type": "image_url", "image_url": f"data:image/jpeg;base64,{image_b64}"},
        ],
    }
])

transcript = ""
for chunk in stream:
    print(chunk.content, end="", flush=True)
    transcript += chunk.content

print()

if os.path.exists("photo.jpg") : 
    os.remove("photo.jpg")

