import numpy as np
try:
    import faiss
except Exception:
    faiss = None
from openai import OpenAI

def main():
    client = OpenAI()
    docs = [
        "RAG는 외부 문서를 검색해 생성 응답의 정확도를 높인다.",
        "Function Calling은 LLM이 외부 도구를 호출하는 패턴이다.",
        "Hugging Face는 오픈소스 모델과 데이터셋 허브를 제공한다."
    ]

    emb = client.embeddings.create(model="text-embedding-3-small", input=docs)
    X = np.array([d.embedding for d in emb.data], dtype="float32")

    if faiss is None:
        print("faiss가 설치되지 않았습니다. requirements.txt 설치 후 재시도하세요.")
        return

    index = faiss.IndexFlatL2(X.shape[1])
    index.add(X)

    q = "RAG가 뭐야?"
    qemb = client.embeddings.create(model="text-embedding-3-small", input=[q])
    qv = np.array([qemb.data[0].embedding], dtype="float32")
    _, I = index.search(qv, 2)
    ctx = "\n".join(docs[i] for i in I[0])

    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":f"문서:\n{ctx}\n\n질문:{q}\n답변:"}]
    )
    print(resp.choices[0].message.content)

if __name__ == "__main__":
    main()
