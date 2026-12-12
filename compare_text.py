
def compare_text(original_text, modified_text):
    original = set(original_text.splitlines())
    neu = set(modified_text.splitlines())

    hinzugefuegt = neu - original
    entfernt = original - neu

    return hinzugefuegt, entfernt