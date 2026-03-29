import os
from openai import OpenAI
API_KEY=os.environ.get('OPEN_AI_API_KEY')
client=OpenAI(api_key=API_KEY)

response=client.files.create(
    file=open("customer_support.jsonl","rb"),
    purpose="fine-tune"
)
file_id=response.id
print(f"File-id uploaded in OpenAI : {file_id}")
