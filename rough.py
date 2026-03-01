import google.generativeai as genai

genai.configure(api_key="gen-lang-client-0030139130")

model = genai.GenerativeModel("gemini-2.5-flash")

prompt = "Explain how a neural network learns weights."
response = model.generate_content(prompt)

print(response.text)