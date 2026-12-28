import json

with open("formatted_chat.json", "r", encoding="utf-8") as file:
    chat = json.load(file)

extracted_messages = []
for comment in chat["comments"]:
    second = comment["content_offset_seconds"]
    body = comment["message"]["body"]
    extracted_messages.append(str(second) + " " + body)

with open("output.txt", "w", encoding="utf-8") as outfile:
    for item in extracted_messages:
        print(item, file=outfile)
