from langchain_ollama import ChatOllama

summarizer = ChatOllama(
    model = "gemma4:e4b",
    reasoning = True
) 

SYSTEM_PROMPT = """
You are a summarizer for a study tool, you are given a transcript of a student's notes, identify key points that
the student is most likely to get tested on and summarize those points. Include a simple guid stating what sort 
of questions would likely occur on a test with those topics. For example: if there are multiple words defined it might be
multiple choice. If there are facts it might be true or false. If there's a single key topic it might be a free response 
question. Use reasoning like this to help the student study.
"""

def summarize(notes):
    stream = summarizer.stream([
        {
            "role":"user",
            "content":[
                {"type":"text","text":SYSTEM_PROMPT,
                "type":"text","text":notes},
            ],
             
        }
    ])

    summary = ""
    for chunk in stream:
        print(chunk.content, end="", flush=True)
        summary += chunk.content

    print()
    return summary