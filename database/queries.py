table_products = """
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price INTEGER,
        photo TEXT,
        product_id INTEGER NOT NULL
    ) 
"""

insert_product = "INSERT INTO products (name, price, photo, product_id) VALUES (?, ?, ?, ?)"

table_products_detail = """
    CREATE TABLE IF NOT EXISTS products_detail (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category TEXT,
        description TEXT,
        product_id INTEGER NOT NULL
    )
"""

insert_product_detail = 'INSERT INTO products_detail (category, description, product_id) VALUES (?, ?, ?)'

get_products = """
SELECT name, price, description, category, pr.product_id, pr.photo 
FROM products pr
INNER JOIN products_detail prd on pr.product_id = prd.product_id;
"""

update_product = 'UPDATE {table} SET {field} = ? WHERE product_id = ?'

delete_product_detail = 'DELETE FROM products_detail WHERE product_id = ?'
delete_product_main = 'DELETE FROM products WHERE product_id = ?'

table_staff = """
    CREATE TABLE IF NOT EXISTS staff (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL UNIQUE,
        full_name TEXT,
        added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
"""

insert_staff = "INSERT INTO staff (user_id, full_name) VALUES (?, ?)"

check_staff = "SELECT 1 FROM staff WHERE user_id = ?"

get_staff_list = "SELECT user_id, full_name FROM staff"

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

INSERT_TRIAL_LESSON = "INSERT INTO trial_lessons (name, age) VALUES (?, ?);"

INSERT_LESSON_DETAILS = "INSERT INTO lesson_details (lesson_id, phone, course) VALUES (?, ?, ?);"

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

DELETE_LESSON_DETAILS = "DELETE FROM lesson_details WHERE lesson_id = ?;"
DELETE_TRIAL_LESSON = "DELETE FROM trial_lessons WHERE id = ?;"
