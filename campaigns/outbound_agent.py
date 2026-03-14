def reminder_call(patient, doctor, time):

    return f"""
Hello {patient}.

This is a reminder that you have an appointment
with {doctor} at {time} tomorrow.

Would you like to confirm or reschedule?
"""