class Employee:
    def __init__(self, name, id, phone):
        self.__name = name
        self.__id = id
        self.__phone = phone

    @property
    def name(self):
        return self.__name

    @property
    def id(self):
        return self.__id

    @property
    def phone(self):
        return self.__phone

    @name.setter
    def name(self, name):
        self.__name = name

    @id.setter
    def id(self, id):
        self.__id = id

    @phone.setter
    def phone(self, phone):
        self.__phone = phone

    def __str__(self):
        return f"Name:\t\t{self.name}\nID:\t\t{self.id}\nPhone no.:\t{self.phone}"

def test():
    e1 = Employee("employee 1", "E001", "123456")
    print(e1)

    print()

    e2 = Employee("employee 2", "E002", "123456")
    print(e2)

test()
    