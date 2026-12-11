import json
import os
import torch
from PIL import Image
from diffusers import DiffusionPipeline

def load_character_bible(path="character_bible.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def generate_scene_image(scene_prompt: str, output_path: str = "outputs/scene.png", seed: int = 42):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    bible = load_character_bible()
    identity = bible["identity"]

    full_prompt = (
        f"{identity['immutable_traits']}, {scene_prompt}, "
        f"{identity['visual_style_rules']}, sharp focus on eyes, authentic skin texture"
    )

    negative_prompt = (
        "bindi, tilak, traditional jewelry, heavy makeup, lipstick, eyeshadow, plastic skin, airbrushed, "
        "CGI, 3D render, dark skin, heavy tan, tired, dark circles, messy hair, deformed, blurry, watermark"
    )

    pipe = DiffusionPipeline.from_pretrained(
        "SG161222/RealVisXL_V4.0",
        torch_dtype=torch.float16,
        variant="fp16"
    ).to("cuda")

    # Load IP-Adapter to anchor facial geometry to assets/master_face.png
    pipe.load_ip_adapter(
        "h94/IP-Adapter",
        subfolder="sdxl_models",
        weight_name="ip-adapter-plus-face_sdxl_vit-h.safetensors"
    )
    pipe.set_ip_adapter_scale(0.65)

    master_face = Image.open(identity["master_face_path"]).convert("RGB")

    image = pipe(
        prompt=full_prompt,
        negative_prompt=negative_prompt,
        ip_adapter_image=master_face,
        num_inference_steps=30,
        guidance_scale=5.5,
        width=768,
        height=1344,  # 9:16 vertical aspect ratio for Reels/Shorts
        generator=torch.Generator("cuda").manual_seed(seed)
    ).images[0]

    image.save(output_path)
    return output_path

