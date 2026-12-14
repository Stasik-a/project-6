text = input()
shift = 3

encrypted = ""

for char in text:
    encrypted += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))

print(f'Зашифрований текст: "{encrypted}"')