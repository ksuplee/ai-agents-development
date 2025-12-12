import json
from openai import OpenAI

def get_weather(city: str) -> str:
    return f"{city}: (demo) 18C, Clear"

TOOLS = [{
    "type":"function",
    "function":{
        "name":"get_weather",
        "description":"Get current weather by city",
        "parameters":{
            "type":"object",
            "properties":{"city":{"type":"string"}},
            "required":["city"]
        }
    }
}]

def main():
    client = OpenAI()
    messages = [{"role":"user","content":"서울 날씨 알려줘"}]

    r = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        tools=TOOLS,
    )

    msg = r.choices[0].message
    if msg.tool_calls:
        for tc in msg.tool_calls:
            if tc.function.name == "get_weather":
                args = json.loads(tc.function.arguments)
                result = get_weather(**args)
                messages.append({"role":"tool","tool_call_id":tc.id,"content":result})

        r2 = client.chat.completions.create(model="gpt-4o-mini", messages=messages)
        print(r2.choices[0].message.content)
    else:
        print(msg.content)

if __name__ == "__main__":
    main()
