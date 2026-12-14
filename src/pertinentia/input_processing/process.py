
#empezado el 14/12/26, primer día de este proyecto, y primer dia estudiando para 7mo :)
def validate_input(text):
#validando jajajja 
    if not isinstance(text, str):
        return False
    elif text.strip() == "":
        return False
    else:
        return True

def prepare_input(text):
#correción del texto, para después,
    spltext = text.split()
    correctext = " ".join(spltext)
    return correctext

#returneando invalidos
def receive_input(text):
    if not validate_input(text):
        return None
    else:
        return prepare_input(text)

validate_input("Hola")

