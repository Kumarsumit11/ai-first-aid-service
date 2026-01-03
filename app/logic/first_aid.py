from ..utils.language import translate

def get_first_aid(data):
    disease = data.disease.lower()
    age = data.age
    lang = data.language

    if disease == "fever":
        return translate(
            "Please rest, drink plenty of fluids, and monitor your temperature. If fever exceeds 102°F, consult a doctor.",
            "कृपया आराम करें, अधिक पानी पिएं और तापमान पर नज़र रखें। अगर बुखार 102°F से ज़्यादा हो जाए तो डॉक्टर से संपर्क करें।",
            lang
        )

    elif disease == "cold":
        return translate(
            "Take rest, drink warm fluids, and use steam inhalation. Avoid cold drinks.",
            "आराम करें, गर्म तरल पदार्थ पिएं और भाप लें। ठंडी चीज़ों से बचें।",
            lang
        )

    elif disease == "periods":
        if data.gender.lower() != "female":
            return translate(
                "This condition is applicable only for women.",
                "यह स्थिति केवल महिलाओं के लिए लागू होती है।",
                lang
            )

        return translate(
            "Use a warm compress, stay hydrated, and take proper rest. Light stretching may help.",
            "गर्म सिकाई करें, पानी पिएं और आराम करें। हल्की स्ट्रेचिंग मदद कर सकती है।",
            lang
        )

    else:
        return translate(
            "Currently, I can help only with fever, cold, and periods.",
            "फिलहाल मैं केवल बुखार, सर्दी और पीरियड्स में मदद कर सकता हूँ।",
            lang
        )
