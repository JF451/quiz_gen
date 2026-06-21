from openai import OpenAI
import sys
from pypdf import PdfReader
import json


client = OpenAI()


reader = PdfReader("sample-local-pdf.pdf")

text = ""
for page in reader.pages:
    text += page.extract_text() + "\n"




response = client.responses.create(
    model="gpt-5",
    input=f"""
Return ONLY valid JSON.

Create a list of 5 true/false quiz questions based on this PDF:

{text}

Difficulty: {sys.argv[1]}

Format exactly like:
[
  {{
    "question": "...",
    "answer": true
  }}
]
"""
)

quiz = json.loads(response.output_text)

def dispaly_quiz():
  num_correct = 0
  for q in quiz:
    print(q["question"])

    ans = input("true/false: ").lower()

    correct = "true" if q["answer"] else "false"

    if ans == correct:
        num_correct += 1
  print(f"Number of correct answers is {num_correct} out of {len(quiz)}")


dispaly_quiz()



#print(response.output_text)