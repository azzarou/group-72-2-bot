CREATE_TABLE_TRIAL_LESSONS = """
CREATE TABLE IF NOT EXISTS trial_lessons (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL
);
"""

CREATE_TABLE_LESSON_DETAILS = """
CREATE TABLE IF NOT EXISTS lesson_details (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    lesson_id INTEGER NOT NULL,
    phone TEXT NOT NULL,
    course TEXT NOT NULL,
    FOREIGN KEY (lesson_id) REFERENCES trial_lessons(id)
);
"""

INSERT_TRIAL_LESSON = """
INSERT INTO trial_lessons (name, age) VALUES (?, ?);
"""

INSERT_LESSON_DETAILS = """
INSERT INTO lesson_details (lesson_id, phone, course) VALUES (?, ?, ?);
"""

SELECT_ALL_APPLICATIONS_JOIN = """
SELECT 
    trial_lessons.id,
    trial_lessons.name,
    trial_lessons.age,
    lesson_details.phone,
    lesson_details.course
FROM trial_lessons
INNER JOIN lesson_details ON trial_lessons.id = lesson_details.lesson_id;
"""

DELETE_PRODUCT_DETAILS = "DELETE FROM lesson_details WHERE lesson_id = ?"

DELETE_PRODUCT_MAIN = "DELETE FROM trial_lessons WHERE id = ?"
