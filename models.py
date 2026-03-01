from collections import UserDict
from datetime import datetime, timedelta


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    """Class for storing contact name. Required field."""
    
    def __init__(self, value):
        super().__init__(value)
    
    @property
    def value(self):
        return self._value
    
    @value.setter
    def value(self, value):
        if not value or not value.strip():
            raise ValueError("Name cannot be empty")
        self._value = value


class Phone(Field):
    """Class for storing phone number with validation (10 digits)."""
    
    def __init__(self, value):
        super().__init__(value)
    
    @property
    def value(self):
        return self._value
    
    @value.setter
    def value(self, value):
        if not self.validate(value):
            raise ValueError("Phone number must contain exactly 10 digits")
        self._value = value
    
    @staticmethod
    def validate(value):
        """Validate that phone number contains exactly 10 digits."""
        return value.isdigit() and len(value) == 10


class Birthday(Field):
    """Class for storing birthday with validation (DD.MM.YYYY format)."""
    
    def __init__(self, value):
        super().__init__(value)
    
    @property
    def value(self):
        return self._value
    
    @value.setter
    def value(self, value):
        try:
            datetime.strptime(value, "%d.%m.%Y")
            self._value = value
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def add_phone(self, phone):
        """Add a phone number to the record."""
        self.phones.append(Phone(phone))
    
    def remove_phone(self, phone):
        """Remove a phone number from the record."""
        phone_to_remove = self.find_phone(phone)
        if phone_to_remove:
            self.phones.remove(phone_to_remove)
        else:
            raise ValueError(f"Phone {phone} not found")
    
    def edit_phone(self, old_phone, new_phone):
        """Edit an existing phone number."""
        phone_to_edit = self.find_phone(old_phone)
        if phone_to_edit:
            phone_to_edit.value = new_phone
        else:
            raise ValueError(f"Phone {old_phone} not found")
    
    def find_phone(self, phone):
        """Find and return a phone number object."""
        for p in self.phones:
            if p.value == phone:
                return p
        return None
    
    def add_birthday(self, birthday):
        """Add birthday to the record."""
        self.birthday = Birthday(birthday)

    def __str__(self):
        phones_str = '; '.join(p.value for p in self.phones)
        birthday_str = f", birthday: {self.birthday.value}" if self.birthday else ""
        return f"Contact name: {self.name.value}, phones: {phones_str}{birthday_str}"


class AddressBook(UserDict):
    """Class for storing and managing contact records."""
    
    def add_record(self, record):
        """Add a record to the address book."""
        self.data[record.name.value] = record
    
    def find(self, name):
        """Find a record by name."""
        return self.data.get(name)
    
    def delete(self, name):
        """Delete a record by name."""
        if name in self.data:
            del self.data[name]
        else:
            raise KeyError(f"Contact {name} not found")
    
    def get_upcoming_birthdays(self):
        """Get list of users whose birthdays are in the next 7 days."""
        today = datetime.today().date()
        upcoming_birthdays = []
        
        for record in self.data.values():
            if record.birthday is None:
                continue
            
            birthday = datetime.strptime(record.birthday.value, "%d.%m.%Y").date()
            birthday_this_year = birthday.replace(year=today.year)
            upcoming_birthday = birthday_this_year if birthday_this_year >= today else birthday_this_year.replace(year=today.year + 1)
            days_until_birthday = (upcoming_birthday - today).days
            
            if 0 <= days_until_birthday <= 7:
                if upcoming_birthday.weekday() == 5:
                    congratulation_date = upcoming_birthday + timedelta(days=2)
                elif upcoming_birthday.weekday() == 6:
                    congratulation_date = upcoming_birthday + timedelta(days=1)
                else:
                    congratulation_date = upcoming_birthday
                
                upcoming_birthdays.append({
                    "name": record.name.value,
                    "congratulation_date": congratulation_date.strftime("%d.%m.%Y")
                })
        
        return upcoming_birthdays
