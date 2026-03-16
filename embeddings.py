import boto3
import json

client = boto3.client(
    "bedrock-runtime",
    region_name="us-east-1"
)
text = "What is AWS Bedrock?"

body = {
    "inputText": text
}

response = client.invoke_model(
    modelId="amazon.titan-embed-text-v1",
    body=json.dumps(body)
)

result = json.loads(response["body"].read())

print(result)