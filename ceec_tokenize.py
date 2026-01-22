import csv
from nltk.tokenize import word_tokenize
from nltk.tag import pos_tag

with open("BENTHAM_056.txt", "r") as f:
    text = f.read()

# print(text)

tokenized_text = word_tokenize(text, language="english")
print(tokenized_text)

pos_tagged_text = pos_tag(tokenized_text, lang="eng")

print(pos_tagged_text)

with open("BENTHAM_056_tokens.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["token id", "Token", "nltk_pos"])
    for i, token in enumerate(pos_tagged_text, start=1):
        writer.writerow([i, token[0], token[1]])
