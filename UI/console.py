from Service.EventService import EventService
from Service.PersonService import PersonService
from Service.RegistrationService import RegistrationService

class UI:
    def __init__(self, person_service: PersonService, event_service: EventService, registration_service: RegistrationService):
        self._person_service = person_service
        self._event_service = event_service
        self._registration_service = registration_service

        self._person_commands = {
            "1": self.ui_add_person,
            "2": self.ui_delete_person,
            "3": self.ui_update_person,
            "4": self.ui_print_all_people,
            "5": self.ui_search_people_by_name,
            "6": self.ui_search_people_by_address,
        }
        self._event_commands = {
            "1": self.ui_add_event,
            "2": self.ui_delete_event,
            "3": self.ui_update_event,
            "4": self.ui_print_all_events,
            "5": self.ui_search_event_by_description,
            "6": self.ui_search_event_by_date,
        }
        self._registration_commands = {
            "1": self.ui_enroll,
            "2": self.ui_print_all_registrations
        }
        self._report_commands = {
            "1": self.ui_get_events_for_person,
            "2": self.ui_max_registrations,
            "3": self.ui_events_with_most_participants,
            "4": self.ui_events_with_no_participations
        }

    def ui_add_person(self):
        """
        reads the person's details from the console, validates the data
        then adds the person to the repository
        """
        person_id = int(input("Enter person ID: "))
        person_name = input("Enter person name: ")
        person_address = input("Enter person address: ")
        self._person_service.add_person(person_id, person_name, person_address)
        print("\nPerson was added successfully.")

    def ui_delete_person(self):
        """
        reads a certain id from the console, searches for the person with the given id
        then deletes the person and all it's registrations
        """
        given_id = int(input("Enter person ID to delete: "))
        self._registration_service.delete_person(given_id)
        print("\nThe person along with all its registrations were successfully deleted.")

    def ui_update_person(self):
        """
        reads the new attributes from the console, then updates the person's attributes
        """
        person_id = int(input("Enter ID of the person to be updated: "))
        new_name = input("Enter new name: ")
        new_address = input("Enter new address: ")
        self._person_service.update_person(person_id, new_name, new_address)
        print("\nPerson was successfully updated.")

    def ui_print_all_people(self):
        """
        prints a list of all the people
        """
        all_people = self._person_service.get_all_people()
        if not all_people:
            print("\nThe list is empty.")
        else:
            print('\n')
            for person in all_people:
                print(person)

    def ui_search_people_by_name(self):
        """
        reads a name from the console, then prints a list of people that match the input name
        """
        name = input("Enter the name: ")
        result = self._person_service.search_people_by_name(name)
        if not result:
            print(f"\nNo people with the name {name} were found.")
        else:
            for person in result:
                print(person)

    def ui_search_people_by_address(self):
        """
        reads an address from the console, then prints a list of people that match the input name
        :return:
        """
        address = input("Enter the address: ")
        result = self._person_service.search_people_by_address(address)
        if not result:
            print(f"\nNo people with the address {address} were found")
        else:
            for person in result:
                print(person)

    def ui_add_event(self):
        """
        reads the event data from the console, validates it then adds it to the repo
        """
        event_id = int(input("Enter event ID: "))
        date = input("Enter event date (DD-MM-YYYY): ")
        time = input("Enter event time (HH:MM): ")
        description = input("Enter event description: ")
        self._event_service.add_event(event_id, date, time, description)
        print("\nEvent added successfully.")

    def ui_delete_event(self):
        """
        reads the event id from the console, then deletes the event, and all registrations made to it
        """
        event_id = int(input("Enter event ID to delete: "))
        self._registration_service.delete_event(event_id)
        print("\nEvent deleted successfully.")

    def ui_update_event(self):
        """
        reads the new data from the console, then validates it and updates the event
        """
        event_id = int(input("Enter event ID to update: "))
        new_date = input("Enter new date (DD-MM-YYYY): ")
        new_time = input("Enter new time (HH:MM): ")
        new_description = input("Enter new description: ")
        self._event_service.update_event(event_id, new_date, new_time, new_description)
        print("\nEvent updated successfully.")

    def ui_print_all_events(self):
        """
        prints a list of all existent events
        """
        all_events = self._event_service.get_all_events()
        if not all_events:
            print("\nThe list is empty.")
        else:
            print('\n')
            for event in all_events:
                print(event)

    def ui_search_event_by_description(self):
        """
        reads an input from the console, then searches in all existent events for
        a description that matches the input
        """
        desc = input("Enter description: ")
        result = self._event_service.search_event_by_description(desc)
        if not result:
            print("\nNo events were found.")
        else:
            for event in result:
                print(event)

    def ui_search_event_by_date(self):
        """
        reads a date from the console, then searches in all existent events for
        an event that has the same date.
        """
        date = input("Enter date (DD-MM-YYYY): ")
        result = self._event_service.search_event_by_date(date)
        if not result:
            print("\nNo events were found.")
        else:
            for event in result:
                print(event)

    def ui_enroll(self):
        """
        reads from the console, the registration id, the person id, and the event id
        """
        reg_id = int(input("Enter registration ID: "))
        person_id = int(input("Enter person ID: "))
        event_id = int(input("Enter event ID: "))
        self._registration_service.enroll(reg_id, person_id, event_id)
        print("\nRegistration added successfully.")

    def ui_print_all_registrations(self):
        """
        prints a list of all registrations
        """
        result = self._registration_service.get_all_registrations()
        if not result:
            print("\nThere are no registrations.")
        else:
            print('\n')
            for reg in result:
                print(reg)

    def ui_get_events_for_person(self):
        try:
            person_id = int(input("Enter person ID: "))
        except ValueError:
            print("Invalid ID! Must be an integer.")
            return

        events = self._registration_service.get_events_for_person(person_id)
        if not events:
            print("This person is not registered to any events.")

        else:
            print("\n--- Events for person ---")
            for event in events:
                print(event)

    def ui_max_registrations(self):
        people = self._registration_service.max_registrations()
        if not people:
            print("No registrations found.")
        else:
            print("\n--- People with most registrations ---")
            for person in people:
                print(person)

    def ui_events_with_most_participants(self):
        top_events = self._registration_service.events_with_most_participants()
        if not top_events:
            print("No events found.")
        else:
            print("\n--- Top 20% events by participants ---")
            for item in top_events:
                print(item)

    def ui_events_with_no_participations(self):
        events = self._registration_service.events_with_no_participants()
        if not events:
            print("No events found.")
        else:
            print("\n---Events with no participants---")
            for event in events:
                print(event)

    @staticmethod
    def print_menu():
        print("\n---Menu---")
        print("1. Person management")
        print("2. Event management")
        print("3. Registration management")
        print("4. Reports")
        print("0. Exit\n")

    @staticmethod
    def print_person_menu():
        print("\n---Person management---")
        print("1. Add person")
        print("2. Delete person")
        print("3. Update person")
        print("4. Show all people")
        print("5. Search people by name")
        print("6. Search people by address")
        print("0. Back\n")

    @staticmethod
    def print_event_menu():
        print("\n---Event management---")
        print("1. Add event")
        print("2. Delete event")
        print("3. Update event")
        print("4. Show all events")
        print("5. Search events by description")
        print("6. Search events by date")
        print("0. Back\n")

    @staticmethod
    def print_reg_menu():
        print("\n---Registration management---")
        print("1. Enroll person to event")
        print("2. Show all registrations")
        print("0. Back\n")

    @staticmethod
    def print_report_menu():
        print("\n---Report Menu---")
        print("1. Show all events a person is participating in")
        print("2. Show the people with the most registrations")
        print("3. Show the first 20% events with the most participants")
        print("4. Show the events with no registrations")
        print("0. Back\n")

    def menu(self):
        self.print_menu()
        option = input("Choose an option: ")
        if not option.isnumeric():
            print("You did not choose a valid option.")
            return self.menu()
        else:
            option = int(option)
            if not 0 <= option <= 4:
                print("You did not choose a valid option.")
                return self.menu()
            else:
                return str(option)

    def person_menu(self):
        self.print_person_menu()
        option = input("Choose an option: ")
        if not option.isnumeric():
            print("You did not choose a valid option.")
            return self.person_menu()
        else:
            option = int(option)
            if not 0 <= option <= 6:
                print("You did not choose a valid option.")
                return self.person_menu()
            else:
                return str(option)

    def event_menu(self):
        self.print_event_menu()
        option = input("Choose an option: ")
        if not option.isnumeric():
            print("You did not choose a valid option.")
            return self.event_menu()
        else:
            option = int(option)
            if not 0 <= option <= 6:
                print("You did not choose a valid option.")
                return self.event_menu()
            else:
                return str(option)

    def reg_menu(self):
        self.print_reg_menu()
        option = input("Choose an option: ")
        if not option.isnumeric():
            print("You did not choose a valid option.")
            return self.reg_menu()
        else:
            option = int(option)
            if not 0 <= option <= 2:
                print("You did not choose a valid option.")
                return self.reg_menu()
            else:
                return str(option)

    def report_menu(self):
        self.print_report_menu()
        option = input("Choose an option: ")
        if not option.isnumeric():
            print("You did not choose a valid option.")
            return self.report_menu()
        else:
            option = int(option)
            if not 0 <= option <= 4:
                print("You did not choose a valid option.")
                return self.report_menu()
            else:
                return str(option)

    def run(self):
        while True:
            choice = self.menu()

            if choice == "1":
                while True:
                    option = self.person_menu()
                    if option == "0":
                        break
                    try:
                        self._person_commands[option]()
                    except ValueError:
                        print("Invalid input. Expected a number.")
                    except Exception as e:
                        print(f"\n[Error]\n{e}")
            elif choice == "2":
                while True:
                    option = self.event_menu()
                    if option == "0":
                        break
                    try:
                        self._event_commands[option]()
                    except ValueError:
                        print("Invalid input. Expected a number.")
                    except Exception as e:
                        print(f"\n[Error]\n{e}")
            elif choice == "3":
                while True:
                    option = self.reg_menu()
                    if option == "0":
                        break
                    try:
                        self._registration_commands[option]()
                    except ValueError:
                        print("Invalid input. Expected a number.")
                    except Exception as e:
                        print(f"\n[Error]\n{e}")
            elif choice == "4":
                while True:
                    option = self.report_menu()
                    if option == "0":
                        break
                    try:
                        self._report_commands[option]()
                    except ValueError:
                        print("Invalid input. Expected a number.")
                    except Exception as e:
                        print(f"\n[Error]\n{e}")
            elif choice == "0":
                print("Bye...")
                break
