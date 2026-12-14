
#empezado el 14/12/26, primer día de este proyecto
def validate_input(text):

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


def receive_input(text):
    if not validate_input(text):
        return None
    else:
        return prepare_input(text)


