from flask import Flask, jsonify, request, Blueprint
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

#Setting up DB
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///crud_database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

#Creating tables in the DB
class Tasks(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.String(300))
    status = db.Column(db.String(50), nullable=False, default='PENDING')
    created_at = db.Column(db.DateTime, default=datetime.now)

def create_tables():
    with app.app_context():
        db.create_all()

@app.route('/')
def home():
    return "Welcome to HOME page !!"

#Create task route
@app.route('/create', methods=['POST'])
def create_task():
    data = request.get_json()
    new_task = Tasks(title = data.get('title'), description = data.get('description'), status = data.get('status'))
    db.session.add(new_task)
    db.session.commit()
    return jsonify(
        {
            "message":"Task created successfully!",
            "id":new_task.id
        }
    )

#Get all tasks route
@app.route('/tasks', methods=['GET'])
def get_all_tasks():
    all_tasks = Tasks.query.all()
    output = []
    for t in all_tasks:
        output.append(
            {
                "id":t.id,
                "title":t.title,
                "description":t.description,
                "status":t.status,
                "created_at":t.created_at
            }
        )
    return output

#Getting task by id route
@app.route('/tasks/<int:id>', methods=['GET'])
def get_task_by_id(id):
    task = Tasks.query.get_or_404(id)
    return {
        "id":task.id,
        "title":task.title,
        "description":task.description,
        "status":task.status,
        "created_at":task.created_at
    }


#Updating a task route
@app.route('/tasks/<int:id>', methods=['PUT'])
def update_task(id):
    task = Tasks.query.get_or_404(id)
    task.title = request.json.get('title')
    task.description = request.json.get('description')
    task.status = request.json.get('status')
    db.session.commit()
    return {
        "id":task.id,
        "title":task.title,
        "description":task.description,
        "status":task.status,
        "created_at":task.created_at
    }


#Deleting a task route
@app.route('/tasks/<int:id>', methods=['DELETE'])
def del_task(id):
    task = Tasks.query.get_or_404(id)
    db.session.delete(task)
    db.session.commit()
    return f"Task with id = {task.id} deleted successfully !!"
    


if __name__ == '__main__':
    create_tables()
    app.run(debug=True)