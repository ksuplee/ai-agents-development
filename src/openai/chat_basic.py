from openai import OpenAI
from src.common.prompts import SYSTEM_AGENT

def main():
    client = OpenAI()
    r = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"system","content":SYSTEM_AGENT},
            {"role":"user","content":"AI 에이전트 개발에서 핵심 개념 3가지를 알려줘."},
        ],
    )
    print(r.choices[0].message.content)

if __name__ == "__main__":
    main()
