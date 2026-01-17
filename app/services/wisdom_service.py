import os
from langchain_ollama import OllamaLLM, OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

# Configuration
OLLAMA_MODEL = "llama3.2:3b"
FAISS_INDEX_PATH = "faiss_index"

# Initialize Ollama
llm = OllamaLLM(model=OLLAMA_MODEL)
embeddings = OllamaEmbeddings(model=OLLAMA_MODEL)

# Load FAISS index
if os.path.exists(FAISS_INDEX_PATH):
    vectorstore = FAISS.load_local(
        FAISS_INDEX_PATH, 
        embeddings, 
        allow_dangerous_deserialization=True
    )
else:
    vectorstore = None

def analyze_user_struggle(text: str, age: int):
    """Analyze the user's text and output 3 spiritual search keywords."""
    prompt = ChatPromptTemplate.from_template(
        "Analyze the following life situation of a {age} year old person: '{text}'\n"
        "Output exactly 3 spiritual search keywords (e.g., Fear, Dharma, Action, Detachment, Love) "
        "relevant to the Bhagavad Gita that best address this situation. "
        "Output ONLY the keywords comma-separated."
    )
    chain = prompt | llm | StrOutputParser()
    response = chain.invoke({"text": text, "age": age})
    return [kw.strip() for kw in response.split(",")]

def get_relevant_verse(keywords: list):
    """Query the FAISS index using keywords and return the top match."""
    if not vectorstore:
        return None
    
    query = " ".join(keywords)
    results = vectorstore.similarity_search(query, k=1)
    
    if results:
        return {
            "text": results[0].page_content,
            "metadata": results[0].metadata
        }
    return None

def synthesize_advice(user_text: str, user_age: int, verse_data: dict, language: str = "English"):
    """Generate personalized spiritual response based on the verse and user situation."""
    is_hindi = language.lower() == "hindi"
    
    if not verse_data:
        if is_hindi:
            return {
                "personalized_wisdom": "मैं यहाँ सुनने के लिए हूँ। हालाँकि मुझे अभी कोई विशेष श्लोक नहीं मिला, याद रखें कि हर चुनौती विकास का एक अवसर है।",
                "reflection_question": "आज आप शांति पाने के लिए कौन सा छोटा कदम उठा सकते हैं?"
            }
        return {
            "personalized_wisdom": "I am here to listen. While I couldn't find a specific verse right now, remember that every challenge is an opportunity for growth.",
            "reflection_question": "What is one small step you can take today to find peace?"
        }

    prompt_content = (
        "You are a wise spiritual guide inspired by the Bhagavad Gita. "
        "The user says: '{user_text}' (User age: {user_age})\n\n"
        "Use this relevant Gita verse and its meaning to guide them:\n"
        "Verse: {verse_text}\n"
        "Meaning: {verse_meaning}\n\n"
        "1. Explain how this verse applies to their specific situation.\n"
        "2. Adapt your tone to be suitable for a {user_age} year old.\n"
        "3. End with a single, deep reflection question.\n"
    )

    if is_hindi:
        prompt_content += (
            "IMPORTANT: The user has requested Hindi. Provide your entire response ONLY in Hindi.\n"
            "Output format:\n"
            "Wisdom: [Your advice in Hindi]\n"
            "Reflection: [The question in Hindi]"
        )
    else:
        prompt_content += (
            "Output format:\n"
            "Wisdom: [Your advice in English]\n"
            "Reflection: [The question in English]"
        )

    prompt = ChatPromptTemplate.from_template(prompt_content)
    
    chain = prompt | llm | StrOutputParser()
    response = chain.invoke({
        "user_text": user_text,
        "user_age": user_age,
        "verse_text": verse_data["text"],
        "verse_meaning": verse_data["metadata"]["meaning"]
    })
    
    # Parsing logic
    wisdom = ""
    reflection = ""
    
    if "Wisdom:" in response and "Reflection:" in response:
        parts = response.split("Reflection:")
        wisdom = parts[0].replace("Wisdom:", "").strip()
        reflection = parts[1].strip()
    else:
        wisdom = response
        if is_hindi:
            reflection = "आज आप इस ज्ञान को कैसे लागू कर सकते हैं?"
        else:
            reflection = "How can you apply this wisdom today?"
        
    return {
        "personalized_wisdom": wisdom,
        "reflection_question": reflection
    }


def get_divine_guidance(user_input: dict):
    """Main function to orchestrate the Wisdom Engine."""
    text = user_input.get("text", "")
    age = user_input.get("age", 30)
    language = user_input.get("language", "English")
    
    # Step 1: Analyze Intent
    keywords = analyze_user_struggle(text, age)
    print(f"Keywords Analysis: {keywords}")
    
    # Step 2: Retrieve Verse
    verse_data = get_relevant_verse(keywords)
    
    # Step 3: Synthesize Advice
    advice = synthesize_advice(text, age, verse_data, language)
    
    # Combine results
    return {
        "verse_sanskrit_english": verse_data["text"] if verse_data else "General Wisdom",
        "metadata": verse_data["metadata"] if verse_data else {},
        "personalized_wisdom": advice["personalized_wisdom"],
        "reflection_question": advice["reflection_question"]
    }

