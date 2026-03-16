import boto3
import json

bedrock_runtime = boto3.client(
    service_name="bedrock-runtime",
    region_name="us-east-1"
)

body = {
    "messages": [
        {
            "role": "user",
            "content": [
                {"text": "Explain AWS Bedrock in simple terms"}
            ]
        }
    ]
}

response = bedrock_runtime.invoke_model(
    modelId="us.amazon.nova-lite-v1:0",
    body=json.dumps(body)
)

result = json.loads(response["body"].read())

print(result)