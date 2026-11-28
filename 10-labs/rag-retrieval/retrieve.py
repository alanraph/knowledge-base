import re

DOCS = {
    "spark": "Broadcast joins can reduce shuffle when one side is small.",
    "quality": "Data quality checks validate uniqueness and completeness.",
    "ml": "Data leakage can make offline model metrics misleading.",
}


def tokens(text):
    return set(re.findall(r"[a-z]+", text.lower()))


def retrieve(query):
    terms = tokens(query)
    ranked = sorted(DOCS.items(), key=lambda pair: len(terms & tokens(pair[1])), reverse=True)
    return [(name, content) for name, content in ranked if terms & tokens(content)]


if __name__ == "__main__":
    for title, passage in retrieve("How do broadcast joins reduce shuffle?"):
        print(title, "-", passage)
