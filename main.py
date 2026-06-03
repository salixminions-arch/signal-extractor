import re

AI_FILLER_PHRASES = [
    "delve", "testament to", "in conclusion", "it is important to note",
    "furthermore", "tapestry", "beacon", "look no further", "moreover"
]

def analyze_text_file(filename):
    print(f"--- Launching SignalExtractor v2.0 on {filename} --- \n")
    
    with open(filename, 'r', encoding='utf-8') as file:
        raw_text = file.read()
    
    sentences = raw_text.split('.')
    
    clean_signals = []
    extracted_data_points = []
    
    # This regular expression pattern looks for numbers, percentages, or years
    # e.g., "45%", "$10,000", "2026", "3.5 billion"
    data_pattern = r'\b\d+(?:[\.,]\d+)?\s*(?:%|percent|billion|million|trillion|dollars|usd)?\b|\$\d+(?:[\.,]\d+)?'

    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue
            
        # 1. Filter out the noise
        contains_filler = any(phrase in sentence.lower() for phrase in AI_FILLER_PHRASES)
        
        if contains_filler:
            continue # Skip this sentence completely
            
        # 2. Mine for hard data signals inside the clean sentences
        found_numbers = re.findall(data_pattern, sentence, flags=re.IGNORECASE)
        
        if found_numbers:
            clean_signals.append(sentence + ".")
            # Save the specific numbers found for our report
            extracted_data_points.extend(found_numbers)
            
    # 3. Output the raw intelligence report
    print("--- HARD DATA EXTRACTION DETECTED ---")
    if extracted_data_points:
        for point in set(extracted_data_points): # 'set' removes duplicate numbers
            print(f"-> [DATA SIGNAL]: {point}")
    else:
        print("-> No hard data points found in this text.")
        
    print("\n--- CONDENSED SIGNAL OUTPUT ---")
    if clean_signals:
        print(" ".join(clean_signals))
    else:
        print("No clean, data-backed sentences found.")

# Trigger the upgraded machine
analyze_text_file("input_text.txt")
