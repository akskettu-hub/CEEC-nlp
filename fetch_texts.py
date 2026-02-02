from CEECxml import get_tei_text, parse_tei_collection, find_root, find_TEIs_from_root
from CEEC_400_data_parser import construct_xml_path_dict
import json


def fetch_ceec_text(
    tei_collection_id: str, letters_to_fetch: list[int], xml_path_dict: dict
) -> dict:
    lettersd = {letter: True for letter in letters_to_fetch}
    tei_collection_path = xml_path_dict[tei_collection_id]

    tei_text_d = parse_tei_collection(
        tei_collection_path,
        print_letter_text=False,
        letters_to_print=lettersd,
    )

    return tei_text_d


def handle_multi_request(requests: dict):
    xml_path_dict = construct_xml_path_dict(data_path="../CEEC-xml/data/CEEC-400/")
    out = []

    for key in requests.keys():
        letters_to_fetch = requests[key]
        # print(key, letters_to_fetch)
        out.append(
            fetch_ceec_text(
                tei_collection_id=key,
                letters_to_fetch=letters_to_fetch,
                xml_path_dict=xml_path_dict,
            )
        )

    return out


def fetch_all_ceec_texts():
    xml_path_dict = construct_xml_path_dict(data_path="../CEEC-xml/data/CEEC-400/")

    tei_text_d = {}

    for key in xml_path_dict:

        print(key, xml_path_dict[key])
        root = find_root(xml_path_dict[key])
        tei_list = find_TEIs_from_root(root)

        ns = {"letterID": "{http://www.w3.org/XML/1998/namespace}id"}

        letter_n_l = []
        for tei in tei_list:
            letterid = tei.get(ns["letterID"])
            # letter_n = int(letterid[-3:])
            letter_n_l.append(letterid)
            tei_text_d[letterid] = get_tei_text(tei)

    return tei_text_d


if __name__ == "__main__":
    all_texts_d = fetch_all_ceec_texts()

    res_json = json.dumps(all_texts_d, indent=4, ensure_ascii=False)
    # print(res)
    with open("results/all_texts_test.json", "w") as f:
        f.write(res_json)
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

    b = handle_multi_request(requests=get_these)

    print(len(b))
    print(json.dumps(b, indent=4))
    """

    """
    letters_to_print = [56]
    lettersd = {letter: True for letter in letters_to_print}
    xml_path_dict = construct_xml_path_dict(data_path="./data/CEEC-400/")
    tei_collection_id = "FBENTHAJ"
    tei_collection_path = xml_path_dict[tei_collection_id]

    ref = parse_tei_collection(
        tei_collection_path,
        print_letter_text=True,
        letters_to_print=lettersd,
        return_single_letter=True,
    )

    if ref is not None:
        with open("BENTHAM_056.txt", "w") as text_file:
            text_file.write(ref)
    """
    """
    letters_to_print = [26]
    lettersd = {letter: True for letter in letters_to_print}
    xml_path_dict = construct_xml_path_dict(data_path="./data/CEEC-400/")
    tei_collection_id = "FYOUNG"
    tei_collection_path = xml_path_dict[tei_collection_id]

    ref = parse_tei_collection(
        tei_collection_path,
        print_letter_text=True,
        letters_to_print=lettersd,
        return_single_letter=True,
    )

    if ref is not None:
        evaluate_dir(ref=ref, hyp_dir_path="eval", write_to_csv=True)
    """
    """

    letters_to_print = [2]
    lettersd = {letter: True for letter in letters_to_print}
    xml_path_dict = construct_xml_path_dict(data_path="./data/CEEC-400/")
    tei_collection_id = "FTWINING"
    tei_collection_path = xml_path_dict[tei_collection_id]

    ref = parse_tei_collection(
        tei_collection_path,
        print_letter_text=True,
        letters_to_print=lettersd,
        return_single_letter=True,
    )
    if ref is not None:

        with open("twining_test_ref.txt", "w") as text_file:
            text_file.write(ref)
    """
