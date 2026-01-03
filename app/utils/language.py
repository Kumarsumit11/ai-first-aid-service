def translate(text_en: str, text_hi: str, lang: str):
    if lang.lower() == "hi":
        return text_hi
    return text_en
