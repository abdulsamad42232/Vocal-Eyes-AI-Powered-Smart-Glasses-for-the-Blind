# 📷 ESP32-CAM → FastAPI Image Upload Pipeline

This project demonstrates a **complete end-to-end pipeline** where an **ESP32-CAM captures images in real time** and sends them to a **FastAPI server**, which **receives and saves the images into a folder**.

This setup is useful for:

* Computer Vision pipelines
* IoT camera systems
* ML model inference pipelines
* Smart surveillance / agriculture / robotics projects

---

## 🧩 System Architecture

```
ESP32-CAM
   │
   │ (HTTP POST – JPEG bytes)
   ▼
FastAPI Server (Python)
   │
   │ (Save image)
   ▼
images/ folder
```

---

## 🛠️ Hardware Requirements

* ESP32-CAM (AI Thinker module)
* USB-to-TTL Programmer (FTDI / CP2102)
* Jumper wires
* Wi-Fi network
* PC / Laptop running Python (Server)

---

## 🔌 ESP32-CAM Wiring (Programming Mode)

| ESP32-CAM | USB-TTL                    |
| --------- | -------------------------- |
| 5V        | 5V                         |
| GND       | GND                        |
| U0R       | TX                         |
| U0T       | RX                         |
| IO0       | GND (ONLY while uploading) |

⚠️ **Important**

* Connect **IO0 → GND** to upload code
* **Remove IO0 → GND** and press **RESET** after upload

---

## 💻 Software Requirements

### ESP32 Side

* Arduino IDE
* ESP32 Board Package installed
* Board selected: **AI Thinker ESP32-CAM**

### Server Side

* Python 3.8+
* FastAPI
* Uvicorn

Install dependencies:

```bash
pip install fastapi uvicorn
```

---

## 📷 ESP32-CAM Code (Image Capture + Send)

The ESP32:

* Connects to Wi-Fi
* Captures JPEG images from the camera
* Sends raw image bytes to the server every second

### 🔑 Key Points

* Uses `esp_camera`
* Sends **raw JPEG bytes**
* Lightweight & ESP32-friendly

```cpp
#include "esp_camera.h"
#include <WiFi.h>
#include <HTTPClient.h>

#define CAMERA_MODEL_AI_THINKER
#include "camera_pins.h"

// WiFi credentials
const char* ssid = "YOUR_WIFI_NAME";
const char* password = "YOUR_WIFI_PASSWORD";

// Server endpoint
const char* serverUrl = "http://SERVER_IP:8000/upload";

unsigned long lastSend = 0;

void setup() {
  Serial.begin(115200);
  Serial.println("\nBooting ESP32-CAM");

  camera_config_t config;
  config.ledc_channel = LEDC_CHANNEL_0;
  config.ledc_timer = LEDC_TIMER_0;

  config.pin_d0 = Y2_GPIO_NUM;
  config.pin_d1 = Y3_GPIO_NUM;
  config.pin_d2 = Y4_GPIO_NUM;
  config.pin_d3 = Y5_GPIO_NUM;
  config.pin_d4 = Y6_GPIO_NUM;
  config.pin_d5 = Y7_GPIO_NUM;
  config.pin_d6 = Y8_GPIO_NUM;
  config.pin_d7 = Y9_GPIO_NUM;

  config.pin_xclk = XCLK_GPIO_NUM;
  config.pin_pclk = PCLK_GPIO_NUM;
  config.pin_vsync = VSYNC_GPIO_NUM;
  config.pin_href = HREF_GPIO_NUM;
  config.pin_sccb_sda = SIOD_GPIO_NUM;
  config.pin_sccb_scl = SIOC_GPIO_NUM;
  config.pin_pwdn = PWDN_GPIO_NUM;
  config.pin_reset = RESET_GPIO_NUM;

  config.xclk_freq_hz = 20000000;
  config.pixel_format = PIXFORMAT_JPEG;
  config.frame_size = FRAMESIZE_QVGA;
  config.jpeg_quality = 12;
  config.fb_count = 1;

  if (esp_camera_init(&config) != ESP_OK) {
    Serial.println("❌ Camera init failed");
    return;
  }

  WiFi.begin(ssid, password);
  Serial.print("Connecting WiFi");
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  Serial.println("\n✅ WiFi connected");
  Serial.println(WiFi.localIP());
}

void sendImage() {
  camera_fb_t *fb = esp_camera_fb_get();
  if (!fb) {
    Serial.println("❌ Camera capture failed");
    return;
  }

  HTTPClient http;
  http.begin(serverUrl);
  http.addHeader("Content-Type", "image/jpeg");

  int responseCode = http.POST(fb->buf, fb->len);

  Serial.print("📤 Response code: ");
  Serial.println(responseCode);

  http.end();
  esp_camera_fb_return(fb);
}

void loop() {
  if (millis() - lastSend > 1000) {
    lastSend = millis();
    sendImage();
  }
}
```

---

## 🖥️ FastAPI Server Code

This server:

* Receives **raw image bytes**
* Saves images with timestamped filenames

```python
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
```

### ▶️ Run Server

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

---

## 🌐 Finding Server IP

Run:

```bash
ipconfig   # Windows
ifconfig   # Linux/Mac
```

Use this IP in ESP32 code:

```cpp
http://YOUR_IP:8000/upload
```

ESP32 and server **must be on the same Wi-Fi network**.

---

## 📁 Output

After running:

```
images/
 ├── img_170xxxx.jpg
 ├── img_170xxxx.jpg
 ├── img_170xxxx.jpg
```

Each file is a valid JPEG captured by ESP32-CAM.

---

## ✅ Success Indicators

### ESP32 Serial Monitor

```
📤 Response code: 200
```

### FastAPI Logs

```
POST /upload 200 OK
```

---

## 🚀 Future Extensions

* 🔁 Replace HTTP with **MQTT**
* 🧠 Add **ML inference on server**
* 📊 Stream to database
* 🎯 Trigger capture via button
* 🌐 Deploy server on cloud

---

## 👤 Author

**Abdul Samad Khan**
Electronics Engineering – NED University
FYDP / Embedded AI Project
