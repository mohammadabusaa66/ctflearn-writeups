text = open("TheMessage.txt", encoding="utf-8").read()

bits = ""
for char in text:
    bits += "0" if char == " " else "1"

message = ""
for i in range(0, len(bits), 8):
    message += chr(int(bits[i:i + 8], 2))

print(message)
