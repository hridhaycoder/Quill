import json
from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain_core.tools import tool
from question_formats import mcq as mcq_format

model = ChatOllama(model="gemma4:e4b")

SYSTEM_PROMPT = """
Use tools to quiz the user based on the given topics

"""

@tool
def mcq(question:str, choices: list, answer:str) -> str:
    """
    Create a simple multiple choice quiz
    Args:
        question: the question to be displayed
        choices: 4 choices for the question, only one can be right
        answer: the right answer, can be a b c or d, nothing else
    
    """

    print(question)

    return json.dumps({
        "type":"mcq",
        "question":question,
        "choices":choices,
        "answer":answer
    })



tools = [mcq]

agent = create_agent(model=model, tools=tools, system_prompt=SYSTEM_PROMPT)


def quiz():
    result = agent.invoke({
        "messages": [
            {"role": "user", "content": "Make a multiple choice question on what is 2+2"}
        ]
    })

    for msg in result["messages"]:
        if msg.type == "tool" and msg.name == "mcq":
            data = json.loads(msg.content)
            mcq_format.question(data["question"],data["choices"], data["answer"])



if __name__ == "__main__":
    questions = quiz()