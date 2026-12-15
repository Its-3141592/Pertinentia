#1era prueba, prueba si el input del usuario es valido para procesarse
from pertinentia.input_processing.processor import validate_input
def test_validate_input_accepts_text():
    assert validate_input("Hello") is True

def test_validate_input_rejects_empty_text():
    assert validate_input("") is False


def test_validate_input_rejects_whitespace():
    assert validate_input("     ") is False


def test_validate_input_rejects_integer():
    assert validate_input(123) is False;

#la segunda prueba, prueba si se preparó correctamente
from pertinentia.input_processing.processor import prepare_input;

def test_prepare_input_removes_extra_spaces():
    assert prepare_input("  Hello   world  ") == "Hello world";

def test_prepare_input_preserves_capitalization():
    assert prepare_input("PERTINENTIA") == "PERTINENTIA";

def test_prepare_input_preserves_punctuation():
    assert prepare_input("Hello,   world!") == "Hello, world!";

#tercera prueba, se prueba si la manera en la que se recive es válida
from pertinentia.input_processing.processor import receive_input;

def test_receive_input_processes_valid_text():
    assert receive_input("  Hello   world  ") == "Hello world";

def test_receive_input_rejects_empty_text():
    assert receive_input("") is None;

def test_receive_input_rejects_integer():
    assert receive_input(123) is None;

from pertinentia.core.controller import PertinentiaController

def test_can_create_instance():
    my_pertinentia = PertinentiaController()
    assert my_pertinentia.name == "pertinentia"
