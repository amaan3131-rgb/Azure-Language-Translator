import requests


def translate_text():
    print("=== Azure Translator ===")

    # User inputs
    key = input("Enter Azure Translator Key: ")
    endpoint = input("Enter Endpoint URL: ")
    location = input("Enter Azure Region: ")

    text = input("Enter text to translate: ")
    target_lang = input("Enter target language code (example: fr, hi, es): ")

    url = f"{endpoint}/translate?api-version=3.0&to={target_lang}"

    headers = {
        "Ocp-Apim-Subscription-Key": key,
        "Ocp-Apim-Subscription-Region": location,
        "Content-Type": "application/json"
    }

    body = [{
        "text": text
    }]

    try:
        response = requests.post(url, headers=headers, json=body)
        result = response.json()

        translated = result[0]['translations'][0]['text']
        print("\n✅ Translated Text:", translated)

    except Exception as e:
        print("\n❌ Error:", str(e))


# Run the translator
translate_text()