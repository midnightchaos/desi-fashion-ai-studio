import os
import sys
import re

def generate_detailed_prompt(base_description):
    """
    Local 'Analyse & Order' heuristic.
    Takes a chaotic user description and structures it into a 
    professional fashion prompt format without using any external APIs.
    """
    if not base_description or len(base_description.strip()) < 2:
        return "Error: Please enter a basic description first."

    # Categories for analysis
    categories = {
        "silhouette": ["a-line", "mermaid", "ballgown", "sheath", "empire", "wrap", "off-shoulder", "halter", "v-neck", "sweetheart", "strapless", "floor-length", "knee-length", "mini", "maxi", "puffed sleeves", "sleeveless", "high-low", "plunging"],
        "fabric": ["silk", "satin", "velvet", "lace", "chiffon", "organza", "tulle", "cotton", "linen", "leather", "sequin", "taffeta", "denim", "brocade", "crepe"],
        "patterns": ["floral", "geometric", "paisley", "striped", "polka dot", "plaid", "embroidery", "damask", "abstract", "solid color"],
        "details": ["ribbons", "bows", "buttons", "zipper", "lace-up", "pleats", "ruffles", "beading", "fringes", "tassels", "corset", "belted", "layered", "transparent", "sheer"],
        "colors": ["red", "blue", "green", "black", "white", "gold", "silver", "pink", "purple", "emerald", "ruby", "navy", "midnight", "crimson", "ivory", "pastel", "neon"]
    }

    # Normalize description
    desc_lower = base_description.lower()
    
    # Extract found attributes
    found = {cat: [] for cat in categories}
    for cat, keywords in categories.items():
        for kw in keywords:
            if re.search(r'\b' + re.escape(kw) + r'\b', desc_lower):
                found[cat].append(kw)

    # Basic type detection (Dress vs Gown vs Outfit)
    garment_type = "garment"
    if "dress" in desc_lower: garment_type = "dress"
    elif "gown" in desc_lower: garment_type = "gown"
    elif "shirt" in desc_lower: garment_type = "shirt"
    elif "suit" in desc_lower: garment_type = "suit"
    elif "skirt" in desc_lower: garment_type = "skirt"

    # 1. Structure the Core (Silhouette + Color + Fabric)
    color_part = found["colors"][0].title() if found["colors"] else "Elegant"
    silhouette_part = ", ".join(found["silhouette"]) if found["silhouette"] else "stunning"
    fabric_part = found["fabric"][0] if found["fabric"] else "luxury fabric"
    
    core_sentence = f"A high-end {silhouette_part} {color_part} {fabric_part} {garment_type}."

    # 2. Add Patterns and Textures
    pattern_part = ""
    if found["patterns"]:
        pattern_part = f" It features refined {', '.join(found['patterns'])} patterns throughout the texture."
    
    # 3. Add Embellishments/Details with positions
    detail_part = ""
    if found["details"]:
        details = found["details"]
        if len(details) >= 1:
            detail_part = f" Intricate {details[0]} are placed elegantly along the structure."
        if len(details) >= 2:
            detail_part += f" Delicate {details[1]} accent the silhouette for a sophisticated look."

    # 4. Global Quality Tags
    quality_tags = (
        "Professional product photography on a dress form, studio lighting with soft shadows, "
        "ultra-high detail, 8k resolution, photorealistic, material texture is crisp and clear, "
        "commercial fashion portfolio quality, sharp focus."
    )

    # Combine into organized prompt
    structured_prompt = f"{core_sentence}{pattern_part}{detail_part}\n\n{quality_tags}"
    
    # If the user prompt had very few keywords, keep their original text as context
    if len(structured_prompt.split()) < 30:
        structured_prompt = f"Detailed fashion design: {base_description}. " + structured_prompt

    return structured_prompt

if __name__ == "__main__":
    if len(sys.argv) > 1:
        user_input = " ".join(sys.argv[1:])
    else:
        print("Desimorph - Analyse & Order (Local AI)")
        user_input = input("Enter a basic dress description: ")
    
    print("\n" + "="*50)
    print("ANALYSING & ORDERING PROMPT...")
    print("="*50 + "\n")
    
    result = generate_detailed_prompt(user_input)
    print(result)
    print("\n" + "="*50)
