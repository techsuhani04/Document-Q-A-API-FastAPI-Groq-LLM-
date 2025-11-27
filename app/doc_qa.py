from app.config import get_groq_client
from pathlib import Path                     

client = get_groq_client()                   

def load_context():                          #Reads document from data/info.txt
    path = Path(__file__).parent / "data" / "info.txt"
    return path.read_text()

def load_prompt_template():                 # Reads prompt from prompts/qa_prompt.txt
    path = Path(__file__).parent / "prompts" / "qa_prompt.txt"
    return path.read_text()

def run_doc_qa(question: str):              # Function that runs the Q&A logic
    context = load_context()                # Load static .txt content
    template_text = load_prompt_template()  # Load prompt with {context} and {question}

    # Formatting the template using built-in .format (no LangChain)
    final_prompt = template_text.format(context=context, question=question)

    #Sending to Groq API
    response = client.chat.completions.create(
        model="llama3-8b-8192",        
        messages=[
            {"role": "user", "content": final_prompt}
        ],
        stream=False
    )

    return response.choices[0].message.content.strip()
