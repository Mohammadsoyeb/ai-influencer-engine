import json
import os
import subprocess

def load_character_bible(path="character_bible.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def generate_cloned_voice(spoken_script: str, output_path: str = "outputs/voiceover.wav"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    bible = load_character_bible()
    voice_cfg = bible["voice"]

    ref_audio = voice_cfg["master_voice_path"]
    ref_text = voice_cfg["reference_text"]

    cmd = [
        "f5-tts_infer-cli",
        "--model", "F5-TTS",
        "--ref_audio", ref_audio,
        "--ref_text", ref_text,
        "--gen_text", spoken_script,
        "--output_dir", os.path.dirname(output_path),
        "--output_file", os.path.basename(output_path)
    ]

    subprocess.run(cmd, check=True)
    return output_path

