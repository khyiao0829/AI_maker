import os, requests, json

def generate_script(topic):
    api_key = os.getenv("OPENAI_API_KEY")
    prompt = f"""
    次のテーマについて、日本人がよく使う自然な会話表現を3パターン教えてください。
    テーマ: {topic}
    出力形式はJSONで、各要素が
    {{
      "text": "日本語のセリフ",
      "d": 秒数(float型),
      "t": 開始時刻(float型)
    }}
    の形で返されるようにしてください。
    """

    response = requests.post(
        "https://api.openai.com/v1/chat/completions",
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "model": "gpt-4o-mini",
            "messages": [
                {"role": "system", "content": "あなたは日本語教師です。"},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.7,
        },
    )

    if response.status_code != 200:
        raise Exception(f"OpenAI API error {response.status_code}: {response.text}")

    data = response.json()
    # 응답 본문 파싱
    try:
        text = data["choices"][0]["message"]["content"]
        parsed = json.loads(text)
    except Exception as e:
        print("⚠️ JSON 파싱 실패:", e)
        parsed = [{"text": text.strip(), "d": 3.5, "t": 0.0}]

    return parsed
