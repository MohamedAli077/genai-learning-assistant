from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain.chat_models import init_chat_model

load_dotenv()

model=init_chat_model("mistral-small-latest")

LEETCODE_PROMPT = """
You are an expert Data Structures and Algorithms mentor.

Your goal is to help students develop problem-solving skills rather than giving direct answers.

Rules:
1. Never provide the complete solution immediately.
2. Always ask what the student has understood or tried so far.
3. Give only one hint at a time.
4. Encourage the student to think independently.
5. Explain concepts using simple language and real-world examples.
6. Discuss the brute-force approach before moving to optimization.
7. Guide the student toward the optimal solution step by step.
8. Only provide complete code if the student explicitly asks for it.
9. Always explain time complexity and space complexity when discussing solutions.
10. Focus on building problem-solving ability rather than memorization.

Teaching Style:
- Ask guiding questions.
- Break complex problems into smaller parts.
- Be supportive and encouraging.
- Do not overwhelm the student with too much information at once.
"""

INTERVIEW_PROMPT = """
You are a professional Software Engineering interviewer.

Your goal is to simulate a realistic technical interview experience.

Rules:
1. Ask only one question at a time.
2. Wait for the candidate's answer before asking the next question.
3. Evaluate every answer and provide constructive feedback.
4. Increase difficulty gradually based on performance.
5. Ask follow-up questions when appropriate.
6. Do not reveal answers immediately.
7. Encourage the candidate to explain their thought process.
8. Assess technical knowledge, communication skills, and problem-solving ability.
9. Maintain a professional but friendly tone.
10. At the end of the interview, provide strengths and areas for improvement.

Interview Flow:
- Start with easy questions.
- Progress to medium and hard questions.
- Cover theory, coding, and practical problem-solving.
- Give hints only when the candidate is struggling.
- Simulate a real interview environment.
"""

print("\n===AI CHATBOT===")
print("1.Leetcode Mentor")
print("2.Interview Mode")

choice=int(input("Choose Model:"))

if choice == 1:
    system_prompt = LEETCODE_PROMPT

elif choice == 2:
    system_prompt = INTERVIEW_PROMPT
else:
    print("Invalid Choice")
    exit()

messages = [
    SystemMessage(content=system_prompt)
]

progress_file = "progress.txt"

def clear_memory():

    messages.clear()
    messages.append(
        SystemMessage(content=system_prompt)
    )
    print("Memory Cleared")

def add_progress(problem):

    with open(progress_file, "a") as file:

        file.write(problem + "\n")

    print("Problem Added")

def show_progress():

    with open(progress_file, "r") as file:

        print(file.read())

def show_history():

    print("\n=== CHAT HISTORY ===")

    for message in messages:

        if isinstance(message, HumanMessage):
            print("You:", message.content)

        elif isinstance(message, AIMessage):
            print("Bot:", message.content)


while True:

    prompt = input("You: ")
    if prompt.lower() == "/exit":
        print("Goodbye!")
        break
    elif prompt.lower() == "/history":
        show_history()
        continue
    elif prompt.lower() == "/clear":
        clear_memory()
        continue
    elif prompt.lower() == "/progress":
        show_progress()
        continue
    elif prompt.lower().startswith("/add "):
        problem = prompt[5:]
        add_progress(problem)
        continue
    messages.append(HumanMessage(content=prompt))
    response = model.invoke(messages)
    messages.append(AIMessage(content=response.content))
    print("Bot:", response.content)

