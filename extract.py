import anthropic
import base64

image = "page28.png"

with open(image, "rb") as f:
    imageData = base64.standard_b64encode(f.read()).decode("utf-8")

client = anthropic.Anthropic()
message = client.messages.create( model = "claude-sonnet-5-5",
                                 max_tokens = 1500,
                                 messages = [{
                                        "role": "user", "content": [
                                        {"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": imageData}},
                                        {"type": "text", "text": "extract the factual information, such as dates figures events etc, from this text."},
                                        ],
                                    }],
                                ) 

for block in message.content:
    if block.type == "text": 
        print(block.text)
