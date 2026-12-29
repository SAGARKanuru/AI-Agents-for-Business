# AI Agents for Business, episode 5: ask questions about your reviews, answered with review IDs
import csv, json, os, re
from langchain.chat_models import init_chat_model

llm = init_chat_model(os.environ["MODEL"], model_provider="openai", temperature=0)
rows = json.load(open("tags.json"))
reviews = {r["id"]: r for r in csv.DictReader(open("reviews.csv"))}
topics = sorted({r["topic"] for r in rows})

while True:
    question = input("\nAsk about the reviews: ").strip()
    if not question:
        break
    topic = llm.invoke(f"Which one of these topics fits the question best: {topics}? "
                       f"Reply with the topic only, or none.\n\n{question}").content.strip()
    if topic not in topics:
        print("No reviews about that.")       # don't let the model guess
        continue
    ids = sorted({r["id"] for r in rows if r["topic"] == topic})
    context = "\n".join(f"[{i}] {reviews[i]['date']} {reviews[i]['stars']}/5 "
                        f"{reviews[i]['text']}" for i in ids)
    answer = llm.invoke("Answer in 3 short sentences, using only these reviews. "
                        f"Cite review IDs like [R123].\n\n{question}\n\n{context}").content
    print(f"[{topic}: {len(ids)} reviews]\n{answer}")
    unknown = set(re.findall(r"R\d{3}", answer)) - set(ids)
    if unknown:
        print("!! cites reviews it was not given:", ", ".join(sorted(unknown)))
