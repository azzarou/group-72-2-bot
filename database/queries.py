CREATE_TABLE_TRIAL_LESSONS = """
CREATE TABLE IF NOT EXISTS trial_lessons (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    phone TEXT NOT NULL
);
"""

INSERT_TRIAL_LESSON = """
INSERT INTO trial_lessons (name, age, phone)
VALUES (?, ?, ?);
"""
