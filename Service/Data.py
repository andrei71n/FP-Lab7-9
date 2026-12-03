def create_data(person_service, event_service, registration_service):
    person_service.add_person(1, "Ana Popescu", "Str. Memorandumului 12")
    person_service.add_person(2, "Mihai Ionescu", "Str. Avram Iancu 5")
    person_service.add_person(3, "Elena Radu", "Str. Horea 34")
    person_service.add_person(4, "Vlad Georgescu", "Str. Clinicilor 8")
    person_service.add_person(5, "Ioana Marin", "Str. Eroilor 21")

    event_service.add_event(10, "15-12-2026", "18:00", "Concert Rock")
    event_service.add_event(11, "10-12-2026", "20:00", "Concert Rock")
    event_service.add_event(12, "20-12-2026", "10:00", "Atelier Python")
    event_service.add_event(13, "05-01-2027", "14:30", "Conferinta AI")
    event_service.add_event(14, "12-01-2027", "19:00", "Seara de Film")
    event_service.add_event(15, "25-01-2027", "17:00", "Hackathon")

    registration_service.enroll(100, 1, 10)
    registration_service.enroll(101, 1, 11)
    registration_service.enroll(102, 1, 12)

    registration_service.enroll(103, 2, 12)
    registration_service.enroll(104, 2, 13)
    registration_service.enroll(105, 2, 14)

    registration_service.enroll(106, 3, 12)
    registration_service.enroll(107, 4, 12)
    registration_service.enroll(108, 5, 13)