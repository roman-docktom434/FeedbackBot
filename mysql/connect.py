from config import HOST, PORT, USER, PASSWORD, DB
import aiomysql


class Database:
    pool = None
    @classmethod
    async def create_pool(cls):
        cls.pool = await aiomysql.create_pool(
        host=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        db=DB,
        autocommit=True
    )

    @classmethod
    async def get_pool(cls):
        return cls.pool

    @classmethod
    async def close_pool(cls):
        if cls.pool:
            cls.pool.close()
            await cls.pool.wait_closed()
            print("База данных успешно отключена.")