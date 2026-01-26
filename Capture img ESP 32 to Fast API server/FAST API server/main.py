from fastapi import FastAPI, Request
import os, time

app = FastAPI()

os.makedirs("images", exist_ok=True)

@app.post("/upload")
async def upload_image(request: Request):
    image_bytes = await request.body()

    filename = f"img_{int(time.time()*1000)}.jpg"
    path = f"images/{filename}"

    with open(path, "wb") as f:
        f.write(image_bytes)

    return {"status": "saved", "filename": filename}
