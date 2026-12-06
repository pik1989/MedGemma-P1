import ollama
import base64

def get_triage(image_path, image_type):
    # Read image
    with open(image_path, "rb") as f:
        image_bytes = base64.b64encode(f.read()).decode("utf-8")

    if image_type == "Chest X-ray":
        prompt = """You are a triage assistant. Look at this Chest X-ray.
        Classify as ONLY ONE: EMERGENCY / URGENT / ROUTINE
        Give reason in 2 lines. Do not give final diagnosis.
        Format:
        Triage: ...
        Reason: ...
        """
    else:
        prompt = """You are a triage assistant. Look at this 12-Lead ECG.
        Classify as ONLY ONE: EMERGENCY / URGENT / ROUTINE
        Give reason in 2 lines. Do not give final diagnosis.
        Format:
        Triage: ...
        Reason: ...
        """

    response = ollama.chat(
        model="medgemma2:e4b",
        messages=[{
            "role": "user",
            "content": prompt,
            "images": [image_bytes]
        }]
    )
    return response['message']['content']