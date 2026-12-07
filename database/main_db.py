import aiosqlite
from database.queries import CREATE_TABLE_TRIAL_LESSONS, INSERT_TRIAL_LESSON

DB_PATH = "database/bot.db"


async def create_table():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(CREATE_TABLE_TRIAL_LESSONS)
        await db.commit()


async def add_trial_lesson(name: str, age: int, phone: str):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(INSERT_TRIAL_LESSON, (name, age, phone))
        await db.commit()
