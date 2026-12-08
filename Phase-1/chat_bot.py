import dotenv
import os
from openai import OpenAI

dotenv.load_dotenv()

print(os.getenv('GROQ_API_KEY'))

llm = OpenAI(
    api_key=os.getenv('GROQ_API_KEY'),
    base_url='https://api.groq.com/openai/v1'
)
messages = []


def bot(message):
    messages.append({
        'role': 'user',
        'content': message
    })
    response = llm.chat.completions.create(model="openai/gpt-oss-20b",
                                           messages=messages)
    response_text = response.choices[0].message.content

    messages.append({
        'role': 'assistant',
        'content': response_text
    })
    return response_text


def chat():
    while True:
        userinput = input(
            "Enter the user query {Enter q to exit}: ").strip().lower()
        if userinput == 'q':
            print('Good luck ')
            break
        botanswer = bot(userinput)
        print(botanswer)


def main():
    chat()


if __name__ == "__main__":
    main()
