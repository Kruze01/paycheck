from calculate_paycheck import *
from enum import Enum

class AttendanceStatus(Enum):
    PRESENT = 1
    ABSENT = 0

class StaffAttendance:
    def __init__(self, attendance_id, event_id, staff_id, staff_status, start_time, end_time, hourly_rate):
        self.__attendance_id = attendance_id
        self.__event_id = event_id
        self.__staff_id = staff_id
        self.__staff_status = staff_status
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
    def staff_id(self):
        return self.__staff_id
    
    @property
    def staff_status(self):
        return self.__staff_status

    @property
    def start_time(self):
        return self.__start_time

    @property
    def end_time(self):
        return self.__end_time

    @property
    def hourly_rate(self):
        return self.__hourly_rate

    @attendance_id.setter
    def attendance_id(self, attendance_id):
        self.__attendance_id = attendance_id

    @event_id.setter
    def event_id(self, event_id):
        self.__event_id = event_id

    @staff_id.setter
    def staff_id(self, staff_id):
        self.__staff_id = staff_id

    @staff_status.setter
    def staff_status(self, staff_status):
        self.__staff_status = staff_status

    @start_time.setter
    def start_time(self, start_time):
        self.__start_time = start_time

    @end_time.setter
    def end_time(self, end_time):
        self.__end_time = end_time

    @hourly_rate.setter
    def hourly_rate(self, hourly_rate):
        self.__hourly_rate = hourly_rate

    def __str__(self):
        return f"Attendance ID:\t{self.attendance_id}\n\
Event ID:\t\t{self.event_id}\n\
Staff ID:\t\t{self.staff_id}\n\
Attendance Status:\t{self.staff_status.name}\n\
Start Time:\t\t{self.start_time}\n\
End Time:\t\t{self.end_time}\n\
Hourly Rate:\t\t{self.hourly_rate}"

    def calculate_paycheck(self):
        if self.status == "absent":
            return 0
        calculate(self.hourly_rate, self.start_time, self.end_time)


def test():
    a1 = StaffAttendance("A1", "W001", "E001", AttendanceStatus.PRESENT, "10:00:00", "14:45:00", 15)
    a2 = StaffAttendance("A2", "S001", "E001", AttendanceStatus.PRESENT, "12:00:00", "16:30:00", 15)
    a3 = StaffAttendance("A3", "S001", "E001", AttendanceStatus.ABSENT, None, None, None)
    print(a1)
    print()
    print(a2)
    print()
    print(a3)
    print()
    a3.staff_status = AttendanceStatus.PRESENT
    a3.hourly_rate = 100
    print(a3)

test()

    