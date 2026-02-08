def generate_questions(keywords):
    return [
        f"Explain your experience with {kw.strip()}."
        for kw in keywords.split(",")[:5]
    ]
