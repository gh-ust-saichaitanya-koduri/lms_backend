# import asyncio
# import os
# from motor.motor_asyncio import AsyncIOMotorClient
# from app.models.users import User
# from beanie import init_beanie
# from dotenv import load_dotenv

# # Load Environment Variables
# load_dotenv()

# async def debug_mongo():
#     # 1. Connect using raw Motor (Bypassing Beanie)
#     uri = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
#     db_name = os.getenv("DB_NAME", "loan_system_db")
    
#     print(f"🔌 Connecting to: {uri}")
#     print(f"📂 Database Name: {db_name}")
    
#     client = AsyncIOMotorClient(uri)
#     db = client[db_name]
    
#     # 2. List all collections in the DB
#     collections = await db.list_collection_names()
#     print(f"📑 Collections found in DB: {collections}")
    
#     if "users" not in collections:
#         print("❌ CRITICAL ERROR: The collection 'users' does not exist in this database!")
#         print("   -> Check if your Compass collection is named 'User', 'users', or something else.")
#         return

#     # 3. Count documents in 'users' (Raw Count)
#     count = await db["users"].count_documents({})
#     print(f"📊 Raw Count in 'users' collection: {count}")
    
#     if count == 0:
#         print("❌ CRITICAL ERROR: The collection exists but is EMPTY.")
#         return

#     # 4. Initialize Beanie and try to fetch
#     print("🚀 Initializing Beanie...")
#     await init_beanie(database=db, document_models=[User])
    
#     beanie_count = await User.count()
#     print(f"🧠 Beanie sees: {beanie_count} users")
    
#     if count > 0 and beanie_count == 0:
#         print("❌ PROBLEM FOUND: Beanie cannot read the data.")
#         print("   -> This usually means the '_class_id' field is missing or filtering strictly.")
        
#         # Fetch one raw document to inspect
#         one_doc = await db["users"].find_one()
#         print(f"🔍 Sample Raw Document: {one_doc}")

# if __name__ == "__main__":
#     asyncio.run(debug_mongo())

