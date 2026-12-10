import anthropic

client = anthropic.Anthropic();
message = client.messages.create( model = "claude-sonnet-5-5",
                                 max_tokens = 500,
                                 messages = [{"role": "user", "content": "hello this is a test"}]) 
print(message.content[0].text)