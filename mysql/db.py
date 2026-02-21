from mysql.connect import Database
from config import DAYS


async def insert_table_purchases(data):
    user_id, item_name, status = data['user_id'], data['item_name'], data['status']
    db_pool = await Database.get_pool()
    async with db_pool.acquire() as conn:
        async with conn.cursor() as cursor:
            sql_insert_purchases = "INSERT INTO purchases (user_id, item_name, status) VALUES (%s, %s, %s)"
            await cursor.execute(sql_insert_purchases, (user_id, item_name, status))


async def get_date():
    db_pool = await Database.get_pool()
    async with db_pool.acquire() as conn:
        async with conn.cursor() as cursor:
            sql_get_date = "SELECT id, user_id, item_name FROM purchases WHERE status = 'PENDING' AND purchase_at <= NOW() - INTERVAL %s DAY ORDER BY purchase_at ASC LIMIT 50"
            await cursor.execute(sql_get_date, (DAYS, ))
            result = await cursor.fetchall()
            return result if result is not None else []

async def get_items(user_id):
    db_pool = await Database.get_pool()
    async with db_pool.acquire() as conn:
        async with conn.cursor() as cursor:
            sql_get_items = "SELECT item_name, id FROM purchases WHERE user_id = %s ORDER BY id DESC LIMIT 3"
            await cursor.execute(sql_get_items, (user_id,))
            result = await cursor.fetchall()
            return result if result is not None else []

async def select_user_avg_rating(user_id):
    db_pool = await Database.get_pool()
    async with db_pool.acquire() as conn:
        async with conn.cursor() as cursor:
            sql_select_abg_rating = "SELECT COUNT(p.user_id) as count_purchases, AVG(f.rating) as average_rating FROM purchases p LEFT JOIN feedback f ON f.purchase_id = p.id WHERE p.user_id = %s"
            await cursor.execute(sql_select_abg_rating, (user_id,))
            result = await cursor.fetchone()
            return result if result is not None else []

async def update_status_sent(id):
    db_pool = await Database.get_pool()
    async with db_pool.acquire() as conn:
        async with conn.cursor() as cursor:
            sql_update_status = "UPDATE purchases SET status = 'SENT' WHERE id = %s"
            await cursor.execute(sql_update_status, (id,))

async def update_status_completed(id):
    db_pool = await Database.get_pool()
    async with db_pool.acquire() as conn:
        async with conn.cursor() as cursor:
            sql_update_status = "UPDATE purchases SET status = 'COMPLETED' WHERE id = %s"
            await cursor.execute(sql_update_status, (id,))

async def insert_feedback(data):
    purchase_id, rating, comment = data['purchase_id'], data['rating'], data['comment']
    db_pool = await Database.get_pool()
    async with db_pool.acquire() as conn:
        async with conn.cursor() as cursor:
            sql_insert_feedback = "INSERT INTO feedback (purchase_id, rating, comment) VALUES (%s, %s, %s)"
            await cursor.execute(sql_insert_feedback, (purchase_id, rating, comment))