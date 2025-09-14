import re

def check_grammar(sentence, lang_code):
    """
    Check if a sentence is grammatically correct based on basic rules.
    """
    # Ensure sentence ends with appropriate punctuation
    if not sentence.endswith(('।', '.', '!', '?')):
        return False

    # Language-specific grammar rules
    if lang_code == 'hi':  # Hindi grammar rules
        # Handle possession structure, like "मेरे पास एक चॉकलेट है"
        if re.search(r"\bमेरे पास\b", sentence) and re.search(r"\bहै\b", sentence):
            return True  # Possession structure with 'है' is valid

        # Check for proper subject-verb agreement for 'हूँ'
        if re.search(r"\bहूँ\b", sentence) and not re.search(r"\bमैं\b", sentence):
            return False  # Missing subject for 'हूँ'
        
        # Check if sentence has proper subject for third-person singular 'है'
        if re.search(r"\bहै\b", sentence) and not re.search(r"\b(वह|यह)\b", sentence):
            return False  # Missing subject for third person singular 'है'
        
        # Check for sentence structure (SVO-like)
        subject = re.search(r"\b(मैं|तुम|वह|यह|वे|हम)\b", sentence)
        verb = re.search(r"\b(हूँ|है|हैं|करते|गया|आया)\b", sentence)
        if subject and not verb:
            return False  # Missing verb after subject

    elif lang_code == 'ta':  # Tamil grammar rules
        # Gender mismatch check
        if re.search(r"\bஅவள்\b", sentence) and re.search(r"\bஅவன்\b", sentence):
            return False  # Gender mismatch
        
        # Ensure there are more than 2 words
        if len(sentence.split()) < 3:
            return False  # Too few words for a complete sentence
        
        # Check for subject-verb agreement
        subject = re.search(r"\b(அவள்|அவன்|நான்|நீ)\b", sentence)
        verb = re.search(r"\b(எடுத்தான்|பார்த்தான்|போகிறேன்|செய்கிறேன்)\b", sentence)
        if subject and not verb:
            return False  # Missing verb after subject

    elif lang_code == 'kn':  # Kannada grammar rules
        # Subject-object mismatch check
        if re.search(r"\bಅವಳು\b", sentence) and re.search(r"\bಮಗ\b", sentence):
            return False  # Subject-object mismatch
        
        # Ensure sentence has at least 3 words
        if len(sentence.split()) < 3:
            return False  # Too few words for a complete sentence
        
        # Check for verb conjugation
        subject = re.search(r"\b(ಅವಳು|ಅವನು|ನಾನು|ನೀವು|ಅವರು)\b", sentence)
        verb = re.search(r"\b(ಮಾಡುತ್ತಾನೆ|ಓಡುತ್ತಾನೆ|ಬರೆದನು|ಹೋಗುತ್ತಿದ್ದೇನೆ)\b", sentence)
        if subject and not verb:
            return False  # Missing verb after subject

    return True


def main():
    print("Welcome to the Indian Language Grammar Checker!")
    print("Supported languages: Hindi, Tamil, Kannada")
    print("Type 'exit' to quit.")

    while True:
        # Prompt for language
        lang = input("Enter the language (Hindi/Tamil/Kannada or 'exit' to quit): ").strip().lower()
        if lang == 'exit':
            print("Goodbye!")
            break

        # Map language input to codes
        lang_code_map = {'hindi': 'hi', 'tamil': 'ta', 'kannada': 'kn'}
        lang_code = lang_code_map.get(lang)
        if not lang_code:
            print("Unsupported language. Please try again.")
            continue

        # Input sentence
        sentence = input(f"Enter a sentence in {lang.capitalize()}: ").strip()

        # Grammar check
        is_correct = check_grammar(sentence, lang_code)
        if is_correct:
            print("The sentence is grammatically correct.")
        else:
            print("The sentence is grammatically incorrect.")
        print("-" * 50)


if __name__ == "__main__":
    main()
