import sounddevice as sd
import queue
import json
from vosk import Model, KaldiRecognizer

# Path to model
model = Model("/Users/mretulmadavb/vosk-model/vosk-model-small-en-us-0.15")

recognizer = KaldiRecognizer(model, 16000)
q = queue.Queue()

def callback(indata, frames, time, status):
    q.put(bytes(indata))

with sd.RawInputStream(samplerate=16000,
                       blocksize=8000,
                       dtype='int16',
                       channels=1,
                       callback=callback):
    
    print("🎤 Speak now...")
    
    while True:
        data = q.get()
        if recognizer.AcceptWaveform(data):
            result = json.loads(recognizer.Result())
            print("You said:", result["text"])
            break