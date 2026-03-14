from backend.scheduler import book_appointment

def book_tool(name, doctor, date, time):

    result = book_appointment(name, doctor, date, time)

    return result