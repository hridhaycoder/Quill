from langchain_ollama import ChatOllama
import cv2
import base64
import os



VISION_MODEL = "qwen3-vl:4b"
SUMMARY_MODEL = "gemma4:e4b"
TEXT_MODEL = "gemma4:e4b"



transcriber = ChatOllama(
    model="qwen3-vl:4b"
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
        print(frame)
        cv2.imwrite("photo.jpg",frame)
    elif key == ord("q"):
        break

cam.release()
cv2.destroyAllWindows()

with open("photo.jpg", "rb") as f:
    image_b64 = base64.b64encode(f.read()).decode("utf-8")

response = transcriber.invoke([
    {
        "role": "user",
        "content": [
            {"type": "text", "text": "What does the writing say?"},
            {"type": "image_url", "image_url": f"data:image/jpeg;base64,{image_b64}"},
        ],
    }
])

print(response.content)

if os.path.exists() : 
    os.remove("photo.png")

