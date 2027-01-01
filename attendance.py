from calculate_paycheck import *
from enum import Enum

class AttendanceStatus(Enum):
    PRESENT = 1
    ABSENT = 0

class Attendance:
    def __init__(self, attendance_id, event_id, employee_id, status, start_time, end_time, hourly_rate):
        self.__attendance_id = attendance_id
        self.__event_id = event_id
        self.__employee_id = employee_id
        self.__status = status
        self.__start_time = start_time
        self.__end_time = end_time
        self.__hourly_rate = hourly_rate

    @property
    def attendance_id(self):
        return self.__attendance_id

    @property
    def event_id(self):
        return self.__event_id

    @property
    def employee_id(self):
        return self.__employee_id
    
    @property
    def status(self):
        return self.__status

    @property
    def start_time(self):
        return self.__start_time

    @property
    def end_time(self):
        return self.__end_time

    @property
    def hourly_rate(self):
        return self.__hourly_rate

    def __str__(self):
        return f"Attendance ID:\t{self.attendance_id}\n\
Event ID:\t\t{self.event_id}\n\
Employee ID:\t\t{self.employee_id}\n\
Attendance Status:\t{self.status.name}\n\
Start Time:\t\t{self.start_time}\n\
End Time:\t\t{self.end_time}\n\
Hourly Rate:\t\t{self.hourly_rate}"

    def calculate_paycheck(self):
        if self.status == "absent":
            return 0
        calculate(self.hourly_rate, self.start_time, self.end_time)


def test():
    a1 = Attendance("A1", "W001", "E001", AttendanceStatus.PRESENT, "10:00:00", "14:45:00", 15)
    a2 = Attendance("A2", "S001", "E001", AttendanceStatus.PRESENT, "12:00:00", "16:30:00", 15)
    a3 = Attendance("A3", "S001", "E001", AttendanceStatus.ABSENT, None, None, None)
    print(a1)
    print()
    print(a2)
    print()
    print(a3)

test()

    