from flask import Blueprint, request, jsonify
from celery_worker.worker import celery_app
from app.models import TaskModel

main_bp = Blueprint("main", __name__)

@main_bp.route("/api/tasks/create", methods=["POST"])
def create_task():
    data = request.json
    name = data.get("name")
    payload = data.get("payload", {})
    task_id = TaskModel.create_task(name, payload)
    celery_app.send_task(f"tasks.{name}", args=[task_id, payload])
    return jsonify({"task_id": task_id})

@main_bp.route("/api/tasks", methods=["GET"])
def get_tasks():
    tasks = TaskModel.get_all_tasks()
    for t in tasks:
        t["_id"] = str(t["_id"])
    return jsonify(tasks)

@main_bp.route("/api/tasks/<task_id>/status", methods=["GET"])
def get_status(task_id):
    task = TaskModel.get_task(task_id)
    if not task:
        return jsonify({"error": "Task not found"}), 404
    task["_id"] = str(task["_id"])
    return jsonify(task)
