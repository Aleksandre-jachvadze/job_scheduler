from app.extensions import mongo
from bson.objectid import ObjectId

class TaskModel:
    @staticmethod
    def create_task(name, payload):
        task = {"name": name, "payload": payload, "status": "pending", "logs": []}
        result = mongo.db.tasks.insert_one(task)
        return str(result.inserted_id)

    @staticmethod
    def update_status(task_id, status):
        mongo.db.tasks.update_one({"_id": ObjectId(task_id)}, {"$set": {"status": status}})

    @staticmethod
    def add_log(task_id, log):
        mongo.db.tasks.update_one({"_id": ObjectId(task_id)}, {"$push": {"logs": log}})

    @staticmethod
    def get_task(task_id):
        return mongo.db.tasks.find_one({"_id": ObjectId(task_id)})

    @staticmethod
    def get_all_tasks():
        return list(mongo.db.tasks.find())
