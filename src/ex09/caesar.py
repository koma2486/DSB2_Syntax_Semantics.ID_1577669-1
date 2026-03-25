import sys

def input():
    if len(sys.argv) != 4:
        raise Exception("Неверное количество аргументов")
    
    mode = sys.argv[1]
    text = sys.argv[2]
    shift = int(sys.argv[3])

    if mode == 'decode':
        shift = -shift
    elif mode != 'encode':
        raise Exception("Вводите только encode/decode")

    if not text.isascii():
        raise Exception("Не поддерживает ваш язык") 

    result = []
    for char in text:
        if char.isalpha():
            if char.islower():
                start = ord('a')
            else:
                start = ord('A')
            new_char = chr(start + (ord(char) - start + shift) % 26)
            result.append(new_char)        
        else:
            result.append(char)

    print("".join(result))

if __name__ == "__main__":
    try:
        input()
    except Exception as error:
        print(error)
