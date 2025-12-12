from transformers import pipeline

def main():
    gen = pipeline("text-generation", model="gpt2")
    print(gen("AI agent is", max_new_tokens=40)[0]["generated_text"])

if __name__ == "__main__":
    main()
