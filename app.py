from flask import Flask, request, jsonify

app = Flask(__name__)

# Dummy Database
employees = [
    {
        "id": 1,
        "name": "Naveen",
        "department": "DevOps",
        "salary": 70000
    },
    {
        "id": 2,
        "name": "Rahul",
        "department": "Cloud",
        "salary": 80000
    }
]

# Home Page
@app.route("/")
def home():
    return """
    <h1>Employee Management System</h1>

    <h2>Available APIs</h2>

    <ul>
        <li>GET /employees</li>
        <li>GET /employee/id</li>
        <li>POST /addemployee</li>
        <li>PUT /updateemployee/id</li>
        <li>DELETE /deleteemployee/id</li>
    </ul>
    """

# Get All Employees
@app.route("/employees", methods=["GET"])
def get_employees():
    return jsonify(employees)

# Get Employee By ID
@app.route("/employee/<int:id>", methods=["GET"])
def get_employee(id):

    for employee in employees:
        if employee["id"] == id:
            return jsonify(employee)

    return jsonify({"message": "Employee Not Found"}), 404

# Add Employee
@app.route("/addemployee", methods=["POST"])
def add_employee():

    data = request.get_json()

    new_employee = {
        "id": data["id"],
        "name": data["name"],
        "department": data["department"],
        "salary": data["salary"]
    }

    employees.append(new_employee)

    return jsonify({
        "message": "Employee Added Successfully",
        "employee": new_employee
    })

# Update Employee
@app.route("/updateemployee/<int:id>", methods=["PUT"])
def update_employee(id):

    data = request.get_json()

    for employee in employees:

        if employee["id"] == id:

            employee["name"] = data["name"]
            employee["department"] = data["department"]
            employee["salary"] = data["salary"]

            return jsonify({
                "message": "Employee Updated Successfully",
                "employee": employee
            })

    return jsonify({"message": "Employee Not Found"}), 404

# Delete Employee
@app.route("/deleteemployee/<int:id>", methods=["DELETE"])
def delete_employee(id):

    for employee in employees:

        if employee["id"] == id:

            employees.remove(employee)

            return jsonify({
                "message": "Employee Deleted Successfully"
            })

    return jsonify({"message": "Employee Not Found"}), 404

# Run Application
app.run(host="0.0.0.0", port=5000)
