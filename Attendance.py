import datetime
import json
import os

class AttendanceTracker:
    def __init__(self, data_file='attendance_data.json'):
        self.data_file = data_file
        self.attendance_data = self.load_data()

    def load_data(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                print("Error loading data file. Starting with empty data.")
                return {}
        return {}

    def save_data(self):
        try:
            with open(self.data_file, 'w') as f:
                json.dump(self.attendance_data, f, indent=4)
        except Exception as e:
            print(f"Error saving data: {e}")

    def add_student(self, student_id, name):
        if not isinstance(student_id, str) or not student_id.strip():
            raise ValueError("Student ID must be a non-empty string.")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name must be a non-empty string.")
        if student_id in self.attendance_data:
            raise ValueError("Student ID already exists.")
        self.attendance_data[student_id] = {
            'name': name,
            'attendance': {}
        }
        self.save_data()
        print(f"Student {name} added successfully.")

    def mark_attendance(self, student_id, date, status):
        if student_id not in self.attendance_data:
            raise ValueError("Student ID not found.")
        try:
            date_obj = datetime.datetime.strptime(date, '%Y-%m-%d').date()
        except ValueError:
            raise ValueError("Invalid date format. Use YYYY-MM-DD.")
        if status not in ['present', 'absent']:
            raise ValueError("Status must be 'present' or 'absent'.")
        self.attendance_data[student_id]['attendance'][date] = status
        self.save_data()
        print(f"Attendance marked for {self.attendance_data[student_id]['name']} on {date}: {status}")

    def view_attendance(self, student_id=None):
        if student_id:
            if student_id not in self.attendance_data:
                raise ValueError("Student ID not found.")
            student = self.attendance_data[student_id]
            print(f"Attendance for {student['name']} ({student_id}):")
            for date, status in sorted(student['attendance'].items()):
                print(f"  {date}: {status}")
        else:
            for sid, student in self.attendance_data.items():
                print(f"Student: {student['name']} ({sid})")
                for date, status in sorted(student['attendance'].items()):
                    print(f"  {date}: {status}")
                print()

    def get_attendance_report(self, student_id, start_date=None, end_date=None):
        if student_id not in self.attendance_data:
            raise ValueError("Student ID not found.")
        student = self.attendance_data[student_id]
        attendance = student['attendance']
        if start_date:
            try:
                start = datetime.datetime.strptime(start_date, '%Y-%m-%d').date()
            except ValueError:
                raise ValueError("Invalid start date format.")
        else:
            start = None
        if end_date:
            try:
                end = datetime.datetime.strptime(end_date, '%Y-%m-%d').date()
            except ValueError:
                raise ValueError("Invalid end date format.")
        else:
            end = None

        filtered_attendance = {}
        for date_str, status in attendance.items():
            date_obj = datetime.datetime.strptime(date_str, '%Y-%m-%d').date()
            if (not start or date_obj >= start) and (not end or date_obj <= end):
                filtered_attendance[date_str] = status

        total_days = len(filtered_attendance)
        present_days = sum(1 for s in filtered_attendance.values() if s == 'present')
        absent_days = total_days - present_days
        percentage = (present_days / total_days * 100) if total_days > 0 else 0

        print(f"Report for {student['name']} ({student_id}):")
        print(f"Period: {start_date or 'All'} to {end_date or 'All'}")
        print(f"Total days: {total_days}")
        print(f"Present: {present_days}")
        print(f"Absent: {absent_days}")
        print(f"Attendance percentage: {percentage:.2f}%")

    def remove_student(self, student_id):
        if student_id not in self.attendance_data:
            raise ValueError("Student ID not found.")
        del self.attendance_data[student_id]
        self.save_data()
        print(f"Student {student_id} removed successfully.")

def main():
    tracker = AttendanceTracker()
    while True:
        print("\nAttendance Tracking System")
        print("1. Add Student")
        print("2. Mark Attendance")
        print("3. View Attendance")
        print("4. Get Attendance Report")
        print("5. Remove Student")
        print("6. Exit")
        choice = input("Enter your choice: ").strip()
        try:
            if choice == '1':
                student_id = input("Enter student ID: ").strip()
                name = input("Enter student name: ").strip()
                tracker.add_student(student_id, name)
            elif choice == '2':
                student_id = input("Enter student ID: ").strip()
                date = input("Enter date (YYYY-MM-DD): ").strip()
                status = input("Enter status (present/absent): ").strip().lower()
                tracker.mark_attendance(student_id, date, status)
            elif choice == '3':
                student_id = input("Enter student ID (leave blank for all): ").strip()
                if student_id:
                    tracker.view_attendance(student_id)
                else:
                    tracker.view_attendance()
            elif choice == '4':
                student_id = input("Enter student ID: ").strip()
                start_date = input("Enter start date (YYYY-MM-DD, leave blank for all): ").strip()
                end_date = input("Enter end date (YYYY-MM-DD, leave blank for all): ").strip()
                tracker.get_attendance_report(student_id, start_date or None, end_date or None)
            elif choice == '5':
                student_id = input("Enter student ID: ").strip()
                tracker.remove_student(student_id)
            elif choice == '6':
                print("Exiting...")
                break
            else:
                print("Invalid choice. Please try again.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
