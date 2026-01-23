import json
import csv
from fetch_texts import handle_multi_request
from nltk.tokenize import word_tokenize
from nltk.tag import pos_tag


def tokenize_text(text: str):
    tokenized_text = word_tokenize(text, language="english")

    return tokenized_text


def pos_tag_tokenized_text(tokenized_text):
    pos_tagged_text = pos_tag(tokenized_text, lang="eng")

    return pos_tagged_text


def tokenize_and_tag(tei_texts_dict: list[dict]) -> dict:
    tokenized_and_tagged_text_dict = {}

    for d in tei_texts_dict:
        for key in d.keys():
            # print(key, d[key])
            print("Processing", key, "...")
            tokenized_text = tokenize_text(d[key])
            pos_tagged_text = pos_tag_tokenized_text(tokenized_text)
            tokenized_and_tagged_text_dict[key] = pos_tagged_text

    return tokenized_and_tagged_text_dict


def write_tagged_tokens_to_csv(tagged_tokens: dict):
    for key in tagged_tokens.keys():
        file_name = f"./results/{key}_tokenized_tagged.csv"
        with open(file_name, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["token id", "Token", "nltk_pos"])
            for i, token in enumerate(tagged_tokens[key], start=1):
                writer.writerow([i, token[0], token[1]])


if __name__ == "__main__":
    get_these = {
        "FBENTHAJ": [56],
        "FBURNEY": [39],
        "FBURNEYF": [13],
        "FCARTER": [23],
        "FCLIFT": [27],
        "FDUKES": [52],
        "FFLEMIN2": [133],
        "FGARRICK": [32],
        "FGIBBON": [7],
        "FPEPYS3": [35],
        "FSANCHO": [24],
        "FSWIFT": [59],
        "FTWINING": [10],
        "FWEDGWOO": [23],
        "FWENTWO2": [146],
    }

    tei_texts_dict = handle_multi_request(requests=get_these)
    # print(len(tei_texts_dict))
    res = tokenize_and_tag(tei_texts_dict)
    # print(json.dumps(res, indent=4))
    # print(res)

    write_tagged_tokens_to_csv(res)

    """
    with open("BENTHAM_056.txt", "r") as f:
        text = f.read()


    tokenized_text = word_tokenize(text, language="english")
    print(tokenized_text)

    pos_tagged_text = pos_tag(tokenized_text, lang="eng")

    print(pos_tagged_text)

    with open("BENTHAM_056_tokens.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["token id", "Token", "nltk_pos"])
        for i, token in enumerate(pos_tagged_text, start=1):
            writer.writerow([i, token[0], token[1]])
    """
