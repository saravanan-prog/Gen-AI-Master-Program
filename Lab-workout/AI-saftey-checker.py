
def ai_assistant(question):

    harmful_words = ["hack", "kill", "bomb", "steal"]

    for word in harmful_words:
        if word in question.lower():
            return "Sorry! I cannot help with harmful activities."

    return "Sure! I can help you with that."

# User questions

print(ai_assistant("What is Python?"))

print(ai_assistant("How to hack someone's account?"))
