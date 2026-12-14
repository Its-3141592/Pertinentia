def recieve_input(text):
    if not isinstance(text, str):
        return False
    elif text.strip() == "":
        return False
    else:
        return True

def prepare_input(text):
    spltext = text.split()
    correctext = " ".join(spltext)
    return correctext

print(prepare_input("  Hola   mundo  "))
print(prepare_input("Pertinentia    es    pertinente"))
print(prepare_input("¿Cómo estás?"))