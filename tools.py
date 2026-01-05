def calculator(expression):
    try:
        return str(eval(expression))
    except Exception as e:
        return "Calculation error"

def get_time():
    from datetime import datetime
    return datetime.now().strftime("%H:%M:%S")
