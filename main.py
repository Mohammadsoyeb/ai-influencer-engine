import os
import json
from modules.brain import generate_viral_script
from modules.visual import generate_scene_image
from modules.voice import generate_cloned_voice
from modules.video import animate_talking_head

def run_pipeline(topic: str, mood: str = "viral_hook_intense"):
    print(f"1. Generating viral script for topic: {topic}...")
    script_data = generate_viral_script(topic=topic, mood=mood)
    
    os.makedirs("outputs", exist_ok=True)
    with open("outputs/latest_post.json", "w", encoding="utf-8") as f:
        json.dump(script_data, f, indent=2)

    print("2. Generating face-locked 9:16 image...")
    image_path = generate_scene_image(scene_prompt=script_data["visual_scene_prompt"])

    print("3. Cloning Maya's voice for the script...")
    audio_path = generate_cloned_voice(spoken_script=script_data["spoken_script"])

    print("4. Animating lip-synced Reel...")
    animate_talking_head(image_path=image_path, audio_path=audio_path)

    print("\nDONE! Check the outputs/ folder for your video and caption:")
    print(f"Caption: {script_data['caption']}")

if __name__ == "__main__":
    topic = input("Enter Reel topic (or press Enter for default): ").strip()
    if not topic:
        topic = "Why 90% of freshers fail tech interviews in Bengaluru"
    run_pipeline(topic)

