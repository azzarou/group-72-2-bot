import aiosqlite
from database import queries

DB_PATH = "database/bot.db"

async def create_table():
    async with aiosqlite.connect(DB_PATH) as conn:
        await conn.execute(queries.table_products)
        await conn.execute(queries.table_products_detail)
        await conn.execute(queries.table_staff)
        await conn.execute(queries.CREATE_TABLE_TRIAL_LESSONS)
        await conn.execute(queries.CREATE_TABLE_LESSON_DETAILS)
        await conn.commit()
    print('База данных подключена!')

async def add_product_db(name, price, description, photo, category, product_id):
    async with aiosqlite.connect(DB_PATH) as conn:
        await conn.execute(queries.insert_product, (name, price, photo, product_id))
        await conn.execute(queries.insert_product_detail, (category, description, product_id))
        await conn.commit()

async def get_products_db():
    async with aiosqlite.connect(DB_PATH) as conn:
        cursor = await conn.execute(queries.get_products)
        products = await cursor.fetchall()
    return products

async def update_product_db(field, value, product_id):
    if field in ['name', 'price']:
        table = 'products'
    elif field in ['description', 'category']:
        table = 'products_detail'
    else:
        print(f'Нет таблицы для вашего поля {field}')
        return

    query = queries.update_product.format(table=table, field=field)

    async with aiosqlite.connect(DB_PATH) as conn:
        await conn.execute(query, (value, product_id))
        await conn.commit()

async def delete_product(article):
    async with aiosqlite.connect(DB_PATH) as conn:
        await conn.execute(queries.delete_product_detail, (article,))
        await conn.execute(queries.delete_product_main, (article,))
        await conn.execute(queries.DELETE_LESSON_DETAILS, (article,))
        await conn.execute(queries.DELETE_TRIAL_LESSON, (article,))
        await conn.commit()

async def add_staff_db(user_id, full_name):
    async with aiosqlite.connect(DB_PATH) as conn:
        await conn.execute(queries.insert_staff, (user_id, full_name))
        await conn.commit()

async def is_staff_db(user_id):
    async with aiosqlite.connect(DB_PATH) as conn:
        cursor = await conn.execute(queries.check_staff, (user_id, ))
        row = await cursor.fetchone()
    return row is not None  

async def get_staff_list_db():
    async with aiosqlite.connect(DB_PATH) as conn:
        cursor = await conn.execute(queries.get_staff_list)
        staff_list = await cursor.fetchall()
        return staff_list

async def add_trial_lesson(name, age):
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute(queries.INSERT_TRIAL_LESSON, (name, age))
        await db.commit()
        return cursor.lastrowid

async def add_lesson_details(lesson_id, phone, course):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(queries.INSERT_LESSON_DETAILS, (lesson_id, phone, course))
        await db.commit()

async def get_all_applications():
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute(queries.SELECT_ALL_APPLICATIONS_JOIN)
        return await cursor.fetchall()
