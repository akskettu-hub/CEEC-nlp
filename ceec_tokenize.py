import json
import csv
from fetch_texts import handle_multi_request
from nltk.tokenize import word_tokenize, sent_tokenize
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


def tei_dict_to_plain_text(tei_texts_dict: list[dict]):
    plain_text_dict = {}

    for d in tei_texts_dict:
        for key in d.keys():
            print("Processing", key, "...")
            plain_text_dict[key] = ""
            for paragraph in d[key]:
                plain_text_dict[key] += paragraph + " "

    return plain_text_dict


def tei_dict_sent_tokenize(tei_texts_dict: list[dict]):
    sent_tokenized_text_dict = {}

    for d in tei_texts_dict:
        for key in d.keys():
            print("Processing", key, "...")
            sent_tokenized_text_dict[key] = []
            for paragraph in d[key]:
                sent_tokenized_paragraph_text = sent_tokenize(
                    paragraph, language="english"
                )
                sent_tokenized_text_dict[key].append(sent_tokenized_paragraph_text)

    return sent_tokenized_text_dict


def tei_dict_tokenize(tei_texts_dict: list[dict]):
    sent_tokenized_text_dict = {}

    for d in tei_texts_dict:
        for key in d.keys():
            print("Processing", key, "...")
            sent_tokenized_text_dict[key] = []
            for paragraph in d[key]:
                tokenized_paragraph_text = tokenize_text(paragraph)
                sent_tokenized_text_dict[key].append(tokenized_paragraph_text)

    return sent_tokenized_text_dict


def write_tagged_tokens_to_csv(tagged_tokens: dict):
    for key in tagged_tokens.keys():
        file_name = f"./results/{key}_tokenized_tagged.csv"
        with open(file_name, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["token id", "Token", "nltk_pos"])
            for i, token in enumerate(tagged_tokens[key], start=1):
                writer.writerow([i, token[0], token[1]])


def write_to_json(out_path: str, input_dict: dict):
    res_json = json.dumps(input_dict, indent=4, ensure_ascii=False)
    with open(out_path, "w") as f:
        f.write(res_json)


def open_json(json_path: str):
    with open(json_path, "r") as f:
        data = json.load(f)
    return data


def dict_to_files(text_dict: dict):
    files_d = {}
    for key in text_dict.keys():
        author = key[:-4]
        if author not in files_d:
            files_d[author] = 1

        else:
            files_d[author] += 1

    return files_d


def dict_to_text_files_flat(text_dict: dict, out_path: str):
    for key in text_dict.keys():
        print(key)
        print(text_dict[key])


if __name__ == "__main__":
    data = open_json("results/test123.json")
    print(type(data))
    print(data.keys())
    files = dict_to_files(data)
    print(files)

    dict_to_text_files_flat(text_dict=data, out_path="beans")
    """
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
    res = tei_dict_to_plain_text(tei_texts_dict=tei_texts_dict)
    write_to_json(out_path="results/test123.json", input_dict=res)
    """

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
