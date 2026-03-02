import subprocess, uuid, os, torch
from silero_vad import load_silero_vad, read_audio, get_speech_timestamps
from urllib.parse import urlparse,parse_qs,unquote

model=load_silero_vad()

def extract_mp4(link):
    qs=parse_qs(urlparse(link).query)
    return unquote(qs["url"][0]) if "url" in qs else None

def duration(mp4):
    r=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","default=noprint_wrappers=1:nokey=1",mp4],
                     stdout=subprocess.PIPE,text=True)
    return float(r.stdout.strip())

async def analyze_recording(mp4,lecture):
    if not mp4:
        return {"lecture_id":lecture,"session_minutes":0,"engagement_percent":0}

    dur=duration(mp4)

    wav=f"/tmp/{uuid.uuid4().hex}.wav"
    subprocess.run(["ffmpeg","-y","-i",mp4,"-ac","1","-ar","16000","-vn",wav],
                   stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)

    wav_audio=read_audio(wav,16000)
    speech=get_speech_timestamps(wav_audio,model,sampling_rate=16000)

    os.remove(wav)

    if not speech:
        return {"lecture_id":lecture,"session_minutes":dur/60,"engagement_percent":0}

    first=speech[0]["start"]/16000
    last=speech[-1]["end"]/16000
    engage=last-first

    return {
        "lecture_id":lecture,
        "session_minutes":dur/60,
        "first_speech_min":first/60,
        "last_speech_min":last/60,
        "engagement_window_min":engage/60,
        "engagement_percent":(engage/dur)*100
    }