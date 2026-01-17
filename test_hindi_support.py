import sys
import os

# Add the project root to sys.path
sys.path.append(os.getcwd())

from app.services.wisdom_service import get_divine_guidance

def test_hindi_support():
    print("Testing Hindi support (Hindi Only)...")
    user_input = {
        "text": "I am feeling very anxious about my results.",
        "age": 25,
        "language": "Hindi"
    }
    
    try:
        guidance = get_divine_guidance(user_input)
        print("\n--- Response ---")
        print(f"Verse: {guidance['verse_sanskrit_english']}")
        print(f"Personalized Wisdom:\n{guidance['personalized_wisdom']}")
        print(f"Reflection Question: {guidance['reflection_question']}")
        
        # Check for Hindi characters
        has_hindi = any('\u0900' <= char <= '\u097f' for char in guidance['personalized_wisdom'])
        
        # Check that it's NOT bilingual (no common English markers like "Wisdom_Hindi")
        is_bilingual = "Wisdom_Hindi" in guidance['personalized_wisdom'] or "Reflection_Hindi" in guidance['reflection_question']
        
        if has_hindi and not is_bilingual:
            print("\nSUCCESS: Hindi-only content detected in the response.")
        elif is_bilingual:
            print("\nFAILURE: Response still contains bilingual markers.")
        else:
            print("\nFAILURE: No Hindi content detected.")
            
    except Exception as e:
        print(f"Error during test: {e}")

if __name__ == "__main__":
    test_hindi_support()
