from openai import OpenAI
import base64
import json
import re

client = OpenAI()

def normalize_stirrups(text: str) -> str:
    if not isinstance(text, str):
        return text

    return (
        text.replace("C/(C/ALL)", "C/C(ALL)")
            .replace("/(", "(")
            .replace(")/", ")")
    )


def image_to_base64(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def extract_json_safely(text):
    """
    Extract JSON array from model output safely
    """
    match = re.search(r"\[.*\]", text, re.DOTALL)
    if not match:
        raise ValueError("❌ No JSON array found in LLM response")
    return json.loads(match.group())

def extract_beams_from_images(image_paths, prompt_text):
    content = []

    for img_path in image_paths:
        b64 = image_to_base64(img_path)
        content.append({
            "type": "image_url",
            "image_url": {
                "url": f"data:image/png;base64,{b64}"
            }
        })

    content.append({
        "type": "text",
        "text": (
            "Extract ALL beams from the table.\n"
            "Return ONLY a JSON ARRAY.\n"
            "No explanation. No markdown. No text outside JSON."
        )
    })

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": prompt_text},
            {"role": "user", "content": content}
        ],
        temperature=0
    )

    raw_output = response.choices[0].message.content

    print("\n----- RAW MODEL OUTPUT -----\n")
    print(raw_output)
    print("\n----------------------------\n")

    data = extract_json_safely(raw_output)

    # Normalize stirrup formatting
    for beam in data:
        if "stirrups" in beam:
            for key in ["left", "mid", "right"]:
                beam["stirrups"][key] = normalize_stirrups(
                    beam["stirrups"].get(key, "-")
                )

    return data

