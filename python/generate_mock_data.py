import random
import pandas as pd
from datetime import datetime, timedelta
from common import APRONS

# -------------------------------
# Configuration
# -------------------------------

FIRST_NAMES = [
    "Alex", "Jordan", "Taylor", "Morgan", "Casey", "Riley", "Jamie",
    "Chris", "Avery", "Dylan", "Sam", "Parker", "Quinn", "Logan"
]

LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia",
    "Miller", "Davis", "Rodriguez", "Martinez", "Hernandez"
]

SCHOOLS = [
    "Lincoln Middle School",
    "Roosevelt Middle School",
    "Jefferson Middle School",
    "Washington Academy",
    "Central Charter School"
]

# APRONS = [
#     "Grey",
#     "Green",
#     "Blue",
#     "Black"
# ]

STREETS = [
    "Main St", "Oak Ave", "Maple Rd", "Pine St", "Cedar Ln",
    "Elm St", "Birch Way", "Willow Dr"
]

START_DATE = datetime(2020, 1, 1)
END_DATE = datetime(2025, 12, 31)

# Total number of rows (records) to generate
NUM_RECORDS = 300

# Approximate number of unique kids (each kid will have multiple records over time)
NUM_STUDENTS = 150

# Maximum number of dated rank records per student
MAX_RECORDS_PER_STUDENT = len(APRONS)

# -------------------------------
# Helper Functions
# -------------------------------
def random_name():
    return f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"

def random_address():
    number = random.randint(100, 999)
    street = random.choice(STREETS)
    return f"{number} {street}"

def random_phone():
    return f"555-{random.randint(100,999)}-{random.randint(1000,9999)}"

def random_date():
    delta = END_DATE - START_DATE
    return START_DATE + timedelta(days=random.randint(0, delta.days))

def weighted_rank():
    return random.choices(
        population=APRONS,
        weights=[0.4, 0.3, 0.2, 0.1],
        k=1
    )[0]

# -------------------------------
# Generate Data
# -------------------------------
# We create a set of unique students (stable ID/name/address/phone/school),
# then generate multiple dated records per student where Rank never decreases
# as time moves forward.

def sample_progression(num_records: int):
    """Return a list of ranks of length num_records that is non-decreasing."""
    # Pick how far the student ultimately gets (0..len(RANKS)-1)
    final_idx = random.randint(0, len(APRONS) - 1)

    # Start at Beginner (index 0) and move upward, never decreasing.
    ranks = [APRONS[0]]
    current_idx = 0

    for _ in range(1, num_records):
        # With some probability, advance by 1 rank (but not beyond final_idx)
        if current_idx < final_idx and random.random() < 0.45:
            current_idx += 1
        ranks.append(APRONS[current_idx])

    # Ensure we never exceed the intended final rank
    ranks = [APRONS[min(APRONS.index(r), final_idx)] for r in ranks]
    return ranks


data = []

# Build unique students with stable IDs and personal info
students = []
for student_id in range(1, NUM_STUDENTS + 1):
    students.append({
        "ID": student_id,
        "Name": random_name(),
        "Address": random_address(),
        "Phone Number": random_phone(),
        "School": random.choice(SCHOOLS),
    })

# Generate multiple records per student
for student in students:
    n_records = random.randint(1, MAX_RECORDS_PER_STUDENT)

    # Create sorted dates for this student
    dates = sorted(random_date() for _ in range(n_records))

    # Create a rank progression that is non-decreasing across time
    ranks = sample_progression(n_records)

    for d, r in zip(dates, ranks):
        data.append({
            "ID": student["ID"],
            "Name": student["Name"],
            "Address": student["Address"],
            "Phone Number": student["Phone Number"],
            "School": student["School"],
            "Rank": r,
            "Date": d.strftime("%Y-%m-%d"),
        })

# -------------------------------
# Create DataFrame & Save
# -------------------------------
df = pd.DataFrame(data)
df.sort_values(by=["ID", "Date"], inplace=True)

df.to_csv("../data/bike_mechanic_program_mock_data.csv", index=False)

print("Mock database created: ../data/bike_mechanic_program_mock_data.csv")
print(df.head())
