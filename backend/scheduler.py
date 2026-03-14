appointments = []


def book_appointment(patient_name, doctor, time_slot):

    # check if time already booked
    for appt in appointments:
        if appt["doctor"] == doctor and appt["time"] == time_slot:
            return {
                "status": "conflict",
                "message": f"Doctor {doctor} is not available at {time_slot}."
            }

    appointment = {
        "patient": patient_name,
        "doctor": doctor,
        "time": time_slot
    }

    appointments.append(appointment)

    return {
        "status": "confirmed",
        "message": f"Appointment confirmed with Dr. {doctor} at {time_slot}."
    }


def list_appointments():
    return appointments