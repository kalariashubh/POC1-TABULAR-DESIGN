from utils.pdf_to_image import pdf_to_images
from llm.vision_beam_parser import extract_beams_from_images
from tqdm import tqdm
import json, os, time

PDF_PATH = "input/Beam_06.pdf"
base_name = os.path.splitext(os.path.basename(PDF_PATH))[0]

start_time = time.time()
print("🚀 Starting Beam Extraction Pipeline...\n")

print("📄 Loading extraction prompt...")
with open("prompts/beam_prompt.txt") as f:
    prompt = f.read()
print("✅ Prompt loaded\n")

print("🖼️ Converting PDF to images...")
image_paths = pdf_to_images(PDF_PATH)
print(f"✅ {len(image_paths)} page(s) converted\n")

print("🤖 Sending images to Vision LLM for beam extraction...")
beams = extract_beams_from_images(
    tqdm(image_paths, desc="Processing pages", unit="page"),
    prompt
)
print(f"✅ {len(beams)} beam(s) extracted\n")

print("💾 Saving output JSON...")
os.makedirs("output", exist_ok=True)

output_json_path = os.path.join("output", f"{base_name}.json")

with open(output_json_path, "w") as f:
    json.dump(beams, f, indent=2)

elapsed = time.time() - start_time
print(f"\n🎉 Extraction complete successfully in {elapsed:.2f} seconds")
print(f"📁 Output saved as: {output_json_path}")
