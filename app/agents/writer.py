from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# Load model once (important)
MODEL_NAME = "google/flan-t5-small"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

def writer_agent(query: str, context: str = ""):
    """
    Generates final answer using LLM
    """

    prompt = f"""
    Answer the following question in simple words:

    Question: {query}

    Context (if any): {context}
    """

    inputs = tokenizer(prompt, return_tensors="pt", truncation=True)
    outputs = model.generate(
        **inputs,
        max_new_tokens=150
    )

    answer = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return answer
