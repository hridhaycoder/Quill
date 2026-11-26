import langchain_ollama

quizzer = langchain_ollama.ChatOllama(
    model="gemma4:e4b"
)

PROMPT = ("Make multiple choice quiz questions with an A, B, C, and D option"
"Make sure to initially decide which answer is right before creating the question"
"Attempt to avoid overly ambiguous questions"
"Format it like this"
"Question: "
"A.  choice1     B.  choice2   "
"C.  choice3.    D.  coice4")

for chunk in quizzer.stream(PROMPT):
    print(chunk.content, end="", flush=True)