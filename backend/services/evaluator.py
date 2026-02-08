

from core.llm import llm

def evaluate_answer(question, answer):
    prompt = f"""
    Question: {question}
    Answer: {answer}

    Rate communication, confidence, and clarity (0-10 each)
    and give a short comment.
    """
    return llm.predict(prompt)
