from flask import Flask, request
from gtts import gTTS
from io import BytesIO
import subprocess
import json
app = Flask(__name__)

@app.route('/speak', methods=['POST'])
def speak():
    data = request.json
    raw_text = data['text']

    # Convert string JSON → dictionary
    parsed = json.loads(raw_text)

    # Extract only description
    text = parsed["description"]

    print("Received:", text)

    # Convert to speech (in memory, no file)
    tts = gTTS(text=text, lang='en')
    fp = BytesIO()
    tts.write_to_fp(fp)
    fp.seek(0)

    # Play audio directly
    process = subprocess.Popen(
        ["ffplay", "-nodisp", "-autoexit", "-"],
        stdin=subprocess.PIPE
    )

    process.stdin.write(fp.read())
    process.stdin.close()
    process.wait()

    return {"status": "spoken"}

app.run(host='0.0.0.0', port=5000)