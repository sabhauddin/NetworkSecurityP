from pymongo import MongoClient
uri = "mongodb+srv://sabhauddin000_db_user:Sabah191422@sabhauddin.d4b6xye.mongodb.net/"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)