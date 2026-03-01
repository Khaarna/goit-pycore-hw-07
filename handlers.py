from models import AddressBook, Record


def input_error(func):
    """Decorator for handling user input errors in command functions."""
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            return f"Error: {str(e)}"
        except KeyError:
            return "Error: Contact not found."
        except IndexError:
            return "Error: Invalid command format. Missing arguments."
    
    return inner


@input_error
def add_contact(args, book: AddressBook):
    """Add a new contact or add phone to existing contact."""
    name, phone, *_ = args
    record = book.find(name)
    message = "Contact updated."
    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."
    if phone:
        record.add_phone(phone)
    return message


@input_error
def change_contact(args, book: AddressBook):
    """Change phone number for an existing contact."""
    name, old_phone, new_phone, *_ = args
    record = book.find(name)
    if record is None:
        raise KeyError()
    record.edit_phone(old_phone, new_phone)
    return "Contact updated."


@input_error
def show_phone(args, book: AddressBook):
    """Show phone numbers for a contact."""
    name, *_ = args
    record = book.find(name)
    if record is None:
        raise KeyError()
    return f"{record.name.value}: {'; '.join(p.value for p in record.phones)}"


@input_error
def show_all(book: AddressBook):
    """Show all contacts in the address book."""
    if not book.data:
        return "No contacts found."
    return '\n'.join(str(record) for record in book.data.values())


@input_error
def add_birthday(args, book: AddressBook):
    """Add birthday to a contact."""
    name, birthday, *_ = args
    record = book.find(name)
    if record is None:
        raise KeyError()
    record.add_birthday(birthday)
    return "Birthday added."


@input_error
def show_birthday(args, book: AddressBook):
    """Show birthday for a contact."""
    name, *_ = args
    record = book.find(name)
    if record is None:
        raise KeyError()
    if record.birthday is None:
        return f"{name} has no birthday set."
    return f"{name}'s birthday: {record.birthday.value}"


@input_error
def birthdays(args, book: AddressBook):
    """Show upcoming birthdays in the next 7 days."""
    upcoming = book.get_upcoming_birthdays()
    if not upcoming:
        return "No upcoming birthdays in the next 7 days."
    
    result = "Upcoming birthdays:\n"
    for item in upcoming:
        result += f"{item['name']}: {item['congratulation_date']}\n"
    return result.strip()
