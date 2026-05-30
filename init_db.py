from database.db import create_tables
from database.db import insert_sample_courses

create_tables()
insert_sample_courses()

print("Database Created Successfully")
print("Sample Courses Inserted Successfully")