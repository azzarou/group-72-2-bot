import aiosqlite
from database.queries import (
    CREATE_TABLE_TRIAL_LESSONS,
    CREATE_TABLE_LESSON_DETAILS,
    INSERT_TRIAL_LESSON,
    INSERT_LESSON_DETAILS,
    SELECT_ALL_APPLICATIONS_JOIN,
    DELETE_PRODUCT_DETAILS,
    DELETE_PRODUCT_MAIN,
)

DB_PATH = "database/bot.db"


async def create_table():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(CREATE_TABLE_TRIAL_LESSONS)
        await db.execute(CREATE_TABLE_LESSON_DETAILS)
        await db.commit()


async def add_trial_lesson(name: str, age: int) -> int:
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute(INSERT_TRIAL_LESSON, (name, age))
        await db.commit()
        return cursor.lastrowid


async def add_lesson_details(lesson_id: int, phone: str, course: str):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(INSERT_LESSON_DETAILS, (lesson_id, phone, course))
        await db.commit()


async def get_all_applications():
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute(SELECT_ALL_APPLICATIONS_JOIN)
        return await cursor.fetchall()


async def delete_product(article: str | int):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(DELETE_PRODUCT_DETAILS, (article,))
        await db.execute(DELETE_PRODUCT_MAIN, (article,))
        await db.commit()
