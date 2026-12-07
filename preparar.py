"""Reconstruye los archivos web locales de Amadeus a partir de su APK 6.7."""
import argparse
import hashlib
from pathlib import Path
import re
from shutil import copyfileobj
import sys
from zipfile import BadZipFile, ZipFile


ROOT = Path(__file__).resolve().parent
PAYLOAD = re.compile(
    rb"data:(?:image/webp|audio/mpeg);base64,[A-Za-z0-9+/=]+|H4sI[A-Za-z0-9+/=]{300,}"
)
MARKER = re.compile(rb"\{\{AMADEUS_ASSET_([0-9a-f]{64})\}\}")
SPEECH_FILES = (
    "CREDITOS.txt", "ESPEAK-COPYING.txt", "PIPER-LICENSE.txt", "daniela.onnx.json",
    "daniela63.onnx", "ort-wasm-simd.wasm", "ort-wasm.wasm", "ort.wasm.min.js",
    "piper.mjs", "piper_phonemize.data", "piper_phonemize.wasm",
)


def build(apk):
    template = (ROOT / "interfaz/index.html").read_bytes()
    voice = (ROOT / "interfaz/speech/voice.js").read_bytes()
    with ZipFile(apk) as archive:
        payloads = {}
        for match in PAYLOAD.finditer(archive.read("assets/index.html")):
            data = match.group()
            payloads[hashlib.sha256(data).hexdigest().encode("ascii")] = data
        if set(MARKER.findall(template)).difference(payloads):
            raise ValueError("Faltan recursos de esta interfaz. Usa Amadeus Carmesí 6.7.")
        for name in SPEECH_FILES:
            archive.getinfo("assets/speech/" + name)
        html = MARKER.sub(lambda match: payloads[match[1]], template)
        output = ROOT / "build"
        speech = output / "speech"
        speech.mkdir(parents=True, exist_ok=True)
        for name in SPEECH_FILES:
            with archive.open("assets/speech/" + name) as source, (speech / name).open("wb") as target:
                copyfileobj(source, target)
        (speech / "voice.js").write_bytes(voice)
        (output / "index.html").write_bytes(html)
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("apk", type=Path, help="Ruta a Amadeus_Carmesi_6.7.apk")
    args = parser.parse_args()
    try:
        print(f"Archivos web preparados en {build(args.apk)}")
    except (BadZipFile, KeyError, ValueError, OSError) as error:
        sys.exit(f"No se pudo preparar la interfaz: {error}")
