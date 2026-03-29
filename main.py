import os
from openai import OpenAI
API_KEY=os.environ.get('OPEN_AI_API_KEY')
client=OpenAI(api_key=API_KEY)

model= 'ft:gpt-4o-mini-2024-07-18:pers::DOimzrRA'

#Testing the Fine-tuned model
completion = client.chat.completions.create(
    model=model,
    messages=[{"role":"system","content":"You are a helpful assistant"},{"role":"user","content":"I want to change my shipping address"}]
)
print(completion.choices[0].message.content)




