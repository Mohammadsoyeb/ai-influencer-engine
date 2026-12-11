import json
import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

def load_character_bible(path="character_bible.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def generate_viral_script(topic: str, mood: str = "viral_hook_intense"):
    bible = load_character_bible()
    client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

    personality = bible["personality"]
    mood_instruction = personality["mood_presets"].get(mood, personality["mood_presets"]["viral_hook_intense"])
    viral_rules = "\n".join(f"- {rule}" for rule in personality["viral_rules"])
    quirks = "\n".join(f"- {quirk}" for quirk in personality["human_quirks"])

    prompt = f"""
    {personality['system_prompt']}

    CURRENT MOOD & DELIVERY: {mood_instruction}

    MANDATORY VIRAL RULES:
    {viral_rules}

    PHYSICAL QUIRKS TO INCLUDE IN VISUAL SCENE NOTES:
    {quirks}

    TASK: Write a punchy 20-to-30 second short-form video script (Instagram Reel / YouTube Short) about: "{topic}"

    Return ONLY valid JSON in this exact structure:
    {{
      "hook_text": "The exact 2-second spoken opening line",
      "spoken_script": "Full spoken dialogue including natural pauses (...) and fillers, no stage directions inside spoken text",
      "visual_scene_prompt": "Detailed image prompt describing Maya's outfit, pose, expression, and Bengaluru background for this specific video",
      "caption": "Scroll-stopping Instagram/Shorts caption with 3 relevant hashtags"
    }}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    
    raw_text = response.text.strip().removeprefix("```json").removesuffix("```").strip()
    return json.loads(raw_text)

if __name__ == "__main__":
    result = generate_viral_script("Why 90% of freshers fail tech interviews")
    print(json.dumps(result, indent=2))

