def print_string(text):
    """Приймає рядок і виводить його у консоль."""
    if isinstance(text, str):
        print(text)
    else:
        arg_type_name = type(text).__name__
        print(f"Аргумент має бути рядком, проте був наданий аргумент типу: {arg_type_name}")

def analyze_string_case(text):
    """Аналізує регістр літер у рядку."""
    if not text:
        print("Рядок порожній")
        return
    
    if all(char.isupper() for char in text):
        print("Всі літери великі")
    elif all(char.islower() for char in text):
        print("Всі літери малі")
    else:
        print("Змішаний регістр")

def get_upper_smogtether():
    """Повертає рядок `smogtether` списком літер у верхньому регістрі."""
    return [letter.upper() for letter in "smogtether"]
