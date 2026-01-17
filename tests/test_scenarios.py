import sys
import os

# Add the project root to sys.path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.wisdom_service import get_divine_guidance

def run_test_scenarios():
    personas = [
        {
            "name": "The Student",
            "age": 16,
            "text": "I am scared of failing math. I feel overwhelmed by exams."
        },
        {
            "name": "The Professional",
            "age": 35,
            "text": "I hate my boss and want to quit. My work feels meaningless."
        },
        {
            "name": "The Elder",
            "age": 70,
            "text": "I feel lonely and fear death. I wonder what the purpose of my life was."
        }
    ]

    print("="*50)
    print("Divine Reflection - Scenario Testing")
    print("="*50)

    for persona in personas:
        print(f"\nPERSONA: {persona['name']} (Age: {persona['age']})")
        print(f"INPUT: '{persona['text']}'")
        print("-" * 30)
        
        try:
            response = get_divine_guidance({
                "text": persona["text"],
                "age": persona["age"]
            })
            
            print(f"VERSE: {response['verse_sanskrit_english']}")
            print(f"WISDOM: {response['personalized_wisdom']}")
            print(f"REFLECTION: {response['reflection_question']}")
            
        except Exception as e:
            print(f"ERROR: Failed to get guidance for {persona['name']}: {e}")
        
        print("-" * 50)

if __name__ == "__main__":
    run_test_scenarios()
