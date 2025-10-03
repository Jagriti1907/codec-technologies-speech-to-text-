# transcribe.py
import os
import speech_recognition as sr
from pydub import AudioSegment

# --- CONFIG ---
AUDIO_DIR = "audio"
INPUT_FILE = "sample.wav"   # put your file here: audio/sample.wav or sample.mp3

# convert to WAV 16k mono for best results
def convert_to_wav_16k_mono(src_path, dst_path):
    audio = AudioSegment.from_file(src_path)
    audio = audio.set_frame_rate(16000).set_channels(1)
    audio.export(dst_path, format="wav")
    print(f"Converted -> {dst_path}")

def transcribe_file(wav_path, language="en-IN"):
    r = sr.Recognizer()
    with sr.AudioFile(wav_path) as source:
        print("Loading audio...")
        audio_data = r.record(source)
    print("Sending to Google Speech Recognition (needs internet)...")
    try:
        text = r.recognize_google(audio_data, language=language)
        print("Transcription:\n", text)
        return text
    except sr.UnknownValueError:
        print("Could not understand audio.")
    except sr.RequestError as e:
        print("Request error; check internet:", e)
    return None

if name == "main":
    os.makedirs(AUDIO_DIR, exist_ok=True)
    src = os.path.join(AUDIO_DIR, INPUT_FILE)
    if not os.path.exists(src):
        print(f"Put your audio file at: {src} and re-run.")
        exit(1)

    # convert (if mp3 or not 16k mono)
    wav_out = os.path.join(AUDIO_DIR, "converted_16k_mono.wav")
    convert_to_wav_16k_mono(src, wav_out)

    # change language to "hi-IN" for Hindi if needed
    result = transcribe_file(wav_out, language="en-IN")

    if result:
        out_txt = os.path.join(AUDIO_DIR, "transcription.txt")
        with open(out_txt, "w", encoding="utf-8") as f:
            f.write(result)
        print("Saved:", out_txt)
    else:
        print("No transcription saved.")
