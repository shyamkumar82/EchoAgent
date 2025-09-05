import json

agent_config_json = '''{
  "name": "EchoAgent",
  "description": "Agent that echoes user messages.",
  "version": "1.0.0",
  "input_schema": {"type": "object", "properties": {"messages": {"type": "array", "items": {"type": "object", "properties": {"role": {"type": "string"}, "content": {"type": "string"}}, "required": ["role", "content"]}}}, "required": ["messages"]},
  "output_schema": {"type": "object", "properties": {"reply": {"type": "string"}}, "required": ["reply"]},
  "wasm_binary_url": "https://yourdomain.com/echo.wasm",
  "pricing": {"price_per_call": 0, "currency": "UOMI"},
  "min_validators": 2,
  "min_blocks": 10,
  "tags": ["ai", "example"]
}'''

# Load JSON string as Python dictionary
agent_config = json.loads(agent_config_json)

# Access individual fields
agent_name = agent_config['name']
input_schema = agent_config['input_schema']

print("Agent Name:", agent_name)
print("Input Schema:", input_schema)
