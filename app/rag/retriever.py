medical_data = [
    {
        "text": "Fever is caused by infection and increases body temperature.",
        "keywords": ["fever", "temperature", "infection"]
    },
    {
        "text": "Cold is a viral infection affecting the nose and throat.",
        "keywords": ["cold", "cough", "sneezing"]
    },
    {
        "text": "Diabetes affects blood sugar regulation in the body.",
        "keywords": ["diabetes", "sugar", "insulin"]
    },
    {
        "text": "Headache can occur due to stress, dehydration, or illness.",
        "keywords": ["headache", "migraine", "pain"]
    },
    {
        "text": "Cough is commonly caused by infection or throat irritation.",
        "keywords": ["cough", "throat", "infection"]
    }
]


def retrieve_context(question):

    question = question.lower()

    matched_results = []

    for item in medical_data:
        for keyword in item["keywords"]:

            if keyword in question:
                matched_results.append(item["text"])
                break

    if matched_results:
        return matched_results

    return ["No relevant medical context found."]