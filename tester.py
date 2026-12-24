import json
from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain_core.tools import tool
from question_formats import mcq as mcq_format
from question_formats import true_or_false as true_false_format

model = ChatOllama(model="gemma4:e4b", temperature=0, reasoning = False)

SYSTEM_PROMPT = """
You have to use the given tools to quiz the user based on the given topics, come 
up with the question and answer as given with the arguements and do not generate 
plain text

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

    return json.dumps({
        "type":"mcq",
        "question":question,
        "choices":choices,
        "answer":answer
    })

@tool
def true_false(question: str, answer:str) -> str:
    """
    Create a true or false quiz
    Args:
        question: The question to be displayed and asked
        answer: The correct answer, should be true or false, no caps 
    
    """


    return json.dumps({
        "type":"true_or_false",
        "question":question,
        "answer": answer
    })



tools = [true_false,mcq]

model_with_tools = model.bind_tools(tools=tools, tool_choice="any")
agent = create_agent(model=model_with_tools, tools=tools,system_prompt=SYSTEM_PROMPT)


def quiz():
    result = agent.invoke({
        "messages": [
            {"role": "user", "content": "Make a true or false question on if 2+2 = 4"}
        ]
    })
    print("DEBUG:", result["messages"][-1])
    for i, msg in enumerate(result["messages"]):
        print(i, msg.type, getattr(msg, "name", None), repr(msg.content), getattr(msg, "tool_calls", None))


    for msg in result["messages"]:
        if msg.type == "tool" and msg.name == "mcq":
            data = json.loads(msg.content)
            mcq_format.question(data["question"],data["choices"], data["answer"])
        if msg.type == "tool" and msg.name == "true_or_false":
            data = json.loads(msg.content)
            true_false_format.question(data["question"],data["answer"])



if __name__ == "__main__":
    questions = quiz()