from enum import Enum
class EventStatus(Enum):
    PENDING = 1
    COMPLETED = 2
    CANCELLED = 3

class Event:
    def __init__(self, name, id, date, start_time, end_time, status):
        self.__name = name
        self.__id = id
        self.__date = date
        self.__start_time = start_time
        self.__end_time = end_time
        self.__status = status

    @property
    def name(self):
        return self.__name
    
    @property
    def id(self):
        return self.__id
    
    @property
    def date(self):
        return self.__date

    @property
    def start_time(self):
        return self.__start_time

    @property
    def end_time(self):
        return self.__end_time

    @property
    def status(self):
        return self.__status

    @name.setter
    def name(self, name):
        self.__name = name

    @id.setter
    def id(self, id):
        self.__id = id

    @date.setter
    def date(self, date):
        self.__date = date

    @start_time.setter
    def start_time(self, start_time):
        self.__start_time = start_time

    @end_time.setter
    def end_time(self, end_time):
        self.__end_time = end_time

    @status.setter
    def status(self, status):
        self.__status = status

    def __str__(self):
        return f"Event Name:\t{self.name}\nEvent ID:\t{self.id}\nDate:\t\t{self.date}\nStart Time:\t{self.start_time}\nEnd Time:\t{self.end_time}\nStatus:\t\t{self.status.name}"

def test():
    event1 = Event("Wedding 1", "W001", "01/01/2027 (Friday)", "9:00:00", "18:00:00", EventStatus.COMPLETED)
    print(event1)
    print()

    event2 = Event("Special Event 2", "S001", "01/01/2027 (Friday)", "9:00:00", "18:00:00", EventStatus.PENDING)
    print(event2)
    print()

    event1.name = "For Special Person"
    print(event1)

test()