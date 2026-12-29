# AI Agents for Business, episode 5: tag every review with topics, a feeling and an exact quote
import csv, json, os
from typing import Literal
from pydantic import BaseModel, Field
from langchain.chat_models import init_chat_model

llm = init_chat_model(os.environ["MODEL"], model_provider="openai", temperature=0)

Topic = Literal["taste", "gift box", "damaged box", "late delivery", "grind size",
                "cancel subscription", "price", "support"]

class Mention(BaseModel):
    topic: Topic
    sentiment: Literal["positive", "negative", "neutral"]
    quote: str = Field(description="the exact words from the review")

class ReviewTags(BaseModel):
    mentions: list[Mention]

tagger = llm.with_structured_output(ReviewTags)

reviews = list(csv.DictReader(open("reviews.csv")))
prompts = ["Tag what this customer review talks about. Only use topics it really "
           "mentions, and copy the exact words for each.\n\n" + r["text"] for r in reviews]
results = tagger.batch(prompts, config={"max_concurrency": 8})

rows, dropped = [], 0
for review, tags in zip(reviews, results):
    for m in tags.mentions:
        if m.quote.lower() not in review["text"].lower():
            dropped += 1                      # no exact quote, no count
            continue
        rows.append(dict(id=review["id"], date=review["date"],
                         stars=int(review["stars"]), **m.model_dump()))

json.dump(rows, open("tags.json", "w"), indent=1)
print(f"{len(reviews)} reviews -> {len(rows)} mentions, {dropped} dropped (quote not found)")
