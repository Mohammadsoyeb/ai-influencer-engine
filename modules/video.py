import os
import subprocess

def animate_talking_head(image_path: str, audio_path: str, output_dir: str = "outputs"):
    os.makedirs(output_dir, exist_ok=True)
    
    # Uses SadTalker CLI (installed in Colab setup) to animate face + lip-sync to cloned audio
    cmd = [
        "python", "SadTalker/inference.py",
        "--driven_audio", audio_path,
        "--source_image", image_path,
        "--result_dir", output_dir,
        "--still",
        "--preprocess", "full",
        "--enhancer", "gfpgan"
    ]
    
    subprocess.run(cmd, check=True)
    print(f"Video generated inside {output_dir}/")
    return output_dir

