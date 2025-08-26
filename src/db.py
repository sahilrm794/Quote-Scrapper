import pymongo

def connect_db():
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    db = client["quotes_db"]
    return db

def insert_quotes(quotes):
    db = connect_db()
    collection = db["quotes"]
    for q in quotes:
        collection.insert_one({"quote": q})

def get_quotes(limit=5):
    db = connect_db()
    collection = db["quotes"]
    return [q["quote"] for q in collection.find().limit(limit)]

if __name__ == "__main__":
    print(get_quotes())
