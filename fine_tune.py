import os
from openai import OpenAI
API_KEY=os.environ.get('OPEN_AI_API_KEY')
client=OpenAI(api_key=API_KEY)

file_id='file-PTM6dyP4ErH9hu37qApLBD'

client.fine_tuning.jobs.create(
    training_file=file_id,
    model="gpt-4o-mini-2024-07-18"
)
jobs=client.fine_tuning.jobs.list(limit=10)
model=jobs.data[0].fine_tuned_model
print(model)