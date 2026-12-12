from pymongo import MongoClient
uri = "mongodb+srv://irfanseikh123442_db_user:<@password>@cluster0.6z6avnc.mongodb.net/"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)