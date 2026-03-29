from datasets import load_dataset
import json
ds = load_dataset("Kaludi/Customer-Support-Responses")
train_dataset = ds["train"]
print(train_dataset.features)

with open('customer_support.jsonl' ,'w') as f:
    for row in train_dataset:
        json_line = json.dumps({
            "messages": [
                {"role": "system",
                 "content": "You are a helpful assistant which acts as FAQ Support Assistant for the TMLC Guided Projects in Generative AI Program and answer to user queries."},
                {"role": "user", "content": row['query']},
                {"role": "assistant", "content": row['response']}
            ]
        })
        print(json_line)
        f.write(json_line + '\n')

