import hashlib
import io
import json
import mimetypes
import re
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

WEB_DIR = Path(__file__).resolve().parent
MODELS_DIR = WEB_DIR / 'models'
CACHE_DIR = WEB_DIR / 'audio-cache'
CACHE_DIR.mkdir(parents=True, exist_ok=True)

VOICES_META = [
    {'id': 'if_sara', 'label': 'Sara — Solis Core · Italiano naturale', 'lang': 'it'},
    {'id': 'im_nicola', 'label': 'Nicola — Solis Core · Italiano maschile', 'lang': 'it'},
    {'id': 'ef_dora', 'label': 'Dora — Solis Iberic · Spagnolo', 'lang': 'es'},
    {'id': 'em_alex', 'label': 'Alex — Solis Iberic · Spagnolo maschile', 'lang': 'es'},
    {'id': 'ff_siwis', 'label': 'Siwis — Solis Fralis · Francese', 'lang': 'fr-fr'},
    {'id': 'pf_dora', 'label': 'Dora PT — Portoghese', 'lang': 'pt-br'},
    {'id': 'pm_alex', 'label': 'Alex PT — Portoghese maschile', 'lang': 'pt-br'},
]
VOICE_BY_ID = {v['id']: v for v in VOICES_META}

MODEL_CANDIDATES = ['kokoro-v1.0.int8.onnx', 'kokoro-v1.0.fp16.onnx', 'kokoro-v1.0.onnx']
MODEL_PATH = next((MODELS_DIR / m for m in MODEL_CANDIDATES if (MODELS_DIR / m).exists()), None)
VOICES_PATH = MODELS_DIR / 'voices-v1.0.bin'

if MODEL_PATH is None or not VOICES_PATH.exists():
    raise FileNotFoundError(f'Missing Kokoro model files inside {MODELS_DIR}')

print(f'Loading Kokoro-82M ({MODEL_PATH.name})...')
KOKORO = Kokoro(str(MODEL_PATH), str(VOICES_PATH))
INFER_LOCK = threading.Lock()
print('Kokoro-82M ready on http://127.0.0.1:8765')


def split_sentences(text: str, max_len: int = 240):
    clean = re.sub(r'\s+', ' ', text).strip()
    if not clean:
        return []
    parts = re.split(r'(?<=[.!?…;:])\s+', clean)
    chunks = []
    for p in parts:
        p = p.strip()
        if not p:
            continue
        if len(p) <= max_len:
            chunks.append(p)
        else:
            cur = ''
            for w in p.split(' '):
                if len(cur) + len(w) + 1 > max_len:
                    if cur:
                        chunks.append(cur)
                    cur = w
                else:
                    cur = f'{cur} {w}'.strip()
            if cur:
                chunks.append(cur)
    return chunks or [clean]


def synthesize_wav(text: str, voice_id: str, lang: str, speed: float) -> bytes:
    voice_meta = VOICE_BY_ID.get(voice_id, VOICES_META[0])
    v_id = voice_meta['id']
    v_lang = lang or voice_meta['lang']
    spd = float(min(1.4, max(0.65, speed)))

    key = hashlib.sha256(f'{MODEL_PATH.name}|{v_id}|{v_lang}|{spd:.2f}|{text}'.encode('utf-8')).hexdigest()
    cache_file = CACHE_DIR / f'{key}.wav'
    if cache_file.exists():
        return cache_file.read_bytes()

    chunks = split_sentences(text)
    audio_parts = []
    sample_rate = 24000
    with INFER_LOCK:
        for idx, chunk in enumerate(chunks):
            samples, sr = KOKORO.create(chunk, voice=v_id, speed=spd, lang=v_lang)
            sample_rate = sr
            audio_parts.append(np.asarray(samples, dtype=np.float32))
            if idx < len(chunks) - 1:
                audio_parts.append(np.zeros(int(sr * 0.18), dtype=np.float32))

    combined = np.concatenate(audio_parts) if audio_parts else np.zeros(1, dtype=np.float32)
    buf = io.BytesIO()
    sf.write(buf, combined, sample_rate, format='WAV')
    wav_bytes = buf.getvalue()
    cache_file.write_bytes(wav_bytes)
    return wav_bytes


class SolisVoiceHandler(BaseHTTPRequestHandler):
    def _send_cors(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')

    def do_OPTIONS(self):
        self.send_response(204)
        self._send_cors()
        self.end_headers()

    def do_GET(self):
        path_only = self.path.split('?')[0]
        if path_only == '/api/health':
            payload = json.dumps({
                'ok': True,
                'engine': 'kokoro-82m',
                'model': MODEL_PATH.name,
                'voices': VOICES_META,
            }, ensure_ascii=False).encode('utf-8')
            self.send_response(200)
            self._send_cors()
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return

        rel = 'index.html' if path_only in ('/', '') else path_only.lstrip('/')
        target = (WEB_DIR / rel).resolve()
        if not str(target).startswith(str(WEB_DIR.resolve())) or not target.is_file():
            self.send_error(404)
            return
        data = target.read_bytes()
        ctype, _ = mimetypes.guess_type(str(target))
        self.send_response(200)
        self._send_cors()
        self.send_header('Content-Type', ctype or 'application/octet-stream')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        if self.path.split('?')[0] != '/api/tts':
            self.send_error(404)
            return
        try:
            length = int(self.headers.get('Content-Length', '0'))
            body = json.loads(self.rfile.read(length).decode('utf-8'))
            text = str(body.get('text', '')).strip()
            if not text:
                raise ValueError('Empty text')
            voice_id = str(body.get('voice', 'if_sara'))
            lang = str(body.get('lang', ''))
            speed = float(body.get('speed', 1.0))
            wav_bytes = synthesize_wav(text[:6000], voice_id, lang, speed)
            self.send_response(200)
            self._send_cors()
            self.send_header('Content-Type', 'audio/wav')
            self.send_header('Content-Length', str(len(wav_bytes)))
            self.end_headers()
            self.wfile.write(wav_bytes)
        except Exception as exc:
            err = json.dumps({'ok': False, 'error': str(exc)}).encode('utf-8')
            self.send_response(400)
            self._send_cors()
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(err)))
            self.end_headers()
            self.wfile.write(err)

    def log_message(self, format, *args):
        pass


if __name__ == '__main__':
    server = ThreadingHTTPServer(('127.0.0.1', 8765), SolisVoiceHandler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.shutdown()
