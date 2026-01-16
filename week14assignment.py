def build_class_roster(enrollment_data):
    roster = {}
    for s in enrollment_data:
        roster[s['student_id']] = s['full_name']
    return roster


def verify_attendance(roster_dict, sign_in_ids):
    roster_ids = set(roster_dict)
    signed_ids = set(sign_in_ids)
    return roster_ids - signed_ids, signed_ids - roster_ids


def generate_absence_report(roster_dict, absent_ids):
    report = []
    for i in absent_ids:
        report.append("ABSENT: " + roster_dict[i] + " (ID: " + str(i) + ")")
    return sorted(report)


enrollment = [
    {'student_id': 501, 'full_name': "Sam Porter"},
    {'student_id': 502, 'full_name': "Fragile Express"},
    {'student_id': 503, 'full_name': "Die Hardman"}
]

signed_in = [501, 503, 999]

roster = build_class_roster(enrollment)
absent_ids, unregistered_ids = verify_attendance(roster, signed_in)
report = generate_absence_report(roster, absent_ids)

print("Absent IDs:", absent_ids)
print("Unregistered IDs:", unregistered_ids)
print("Report:", report)