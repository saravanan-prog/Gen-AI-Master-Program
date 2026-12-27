## RAG – Document Hygiene, Chunk Tuning, Model Selection & Noise Filtering


***Document Hygiene***

- Document hygiene means cleaning documents before storing them in a RAG system.

- Why? Clean documents help AI give correct answers.

- Examples:
    - Remove duplicate content.
    - Remove unnecessary spaces.
    - Remove unwanted symbols.
    - Correct spelling mistakes.
    - Remove empty lines.

Before cleaning:

```   
Python is a programming language!!!
Python is a programming language!!!
```
After cleaning:
```
Python is a programming language.
```
 ***Chunk Tuning***

- Chunk tuning means choosing the correct size of text pieces when splitting a document.

- Why? RAG searches small text pieces instead of the entire document.

```
Python is easy.
Python supports AI.
Python supports Machine Learning.
Python supports Data Science.
```
| Chunk   | Content                           |
| ------- | --------------------------------- |
| Chunk 1 | Python is easy.                   |
| Chunk 2 | Python supports AI.               |
| Chunk 3 | Python supports Machine Learning. |
| Chunk 4 | Python supports Data Science.     |

### Model Selection

 Model selection means choosing the correct AI model for a RAG application.

| Model           | Purpose                                    |
| --------------- | ------------------------------------------ |
| Embedding Model | Converts text into numbers (vectors).      |
| LLM Model       | Generates answers using retrieved content. |

### Noise Filtering

- Noise filtering means removing unwanted information from documents.

- Examples of noise:
    - Advertisements
    - Repeated headers and footers
    - Unnecessary symbols
    - Duplicate sentences
    - Irrelevant content

## Practical Example – Simple Python Program
This program demonstrates document cleaning, chunking and noise filtering.

```
import re

document = """
Welcome to our website!!!

Python is easy to learn.

Click here to subscribe.

Python supports AI.
"""

# 1. Noise filtering
clean_text = document.replace(
    "Welcome to our website!!!", ""
)

clean_text = clean_text.replace(
    "Click here to subscribe.", ""
)

# 2. Document hygiene
clean_text = re.sub(r'\s+', ' ', clean_text).strip()

print("Clean Document:")
print(clean_text)

# 3. Chunk tuning
chunks = clean_text.split(".")

print("\nChunks:")

for chunk in chunks:
    if chunk.strip():
        print(chunk.strip())
```