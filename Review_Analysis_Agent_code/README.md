# AI Agents for Business, episode 5: Review Analysis Agent

Reads 500 customer reviews and tells you what to fix first. The model tags each review with topics from a
fixed list, a feeling and the exact words it is based on. Plain Python drops any tag whose quote is not really
in the review, then does all the counting: top complaints, average stars, a count per month, and spikes.
`ask.py` lets you ask questions in plain English and answers only from matching reviews, citing review IDs.
The shop and all 500 reviews are fictional. Tested with langchain 1.7.

```
pip install langchain langchain-openai
export OPENAI_API_KEY="sk-..." MODEL="your-chat-model"
python classify.py   # reviews.csv -> tags.json (500 model calls, 8 at a time)
python report.py     # ranking of complaints, trends and spikes
python ask.py        # ask questions; an empty line quits
python -m http.server 8080   # then open http://localhost:8080/reviews.html
```

To use your own reviews, export them as reviews.csv with the columns id, date, stars, product, text, and edit
the topic list in classify.py and the months in report.py. classify.py makes one model call per review, so
check the cost for your model before you run it on thousands of reviews.
