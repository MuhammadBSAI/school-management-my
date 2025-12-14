import threading
import webview
from flask import Flask, request, redirect, render_template_string, url_for

app = Flask(__name__)
students = []

html_template = """ 
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Student Management System</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
<style>
body { background: #f0f8ff; }
.container { margin-top: 30px; }
table { background: #ffffff; }
h2 { color: #007bff; }
.total-box { margin-top: 20px; padding: 15px; background-color: #d1ecf1; border: 1px solid #bee5eb; border-radius: 5px; font-weight: bold; text-align: center;}
</style>
</head>
<body>
<div class="container">
<h2 class="text-center mb-4">Student Management System</h2>
<form method="POST" class="row g-3 mb-4">
<div class="col-md-3"><input type="text" name="name" class="form-control" placeholder="Student Name" required></div>
<div class="col-md-2"><input type="text" name="class" class="form-control" placeholder="Class" required></div>
<div class="col-md-2"><input type="number" step="0.01" name="admission" class="form-control" placeholder="Admission Fee" required></div>
<div class="col-md-2"><input type="number" step="0.01" name="monthly" class="form-control" placeholder="Monthly Fee" required></div>
<div class="col-md-1">
<select name="admission_status" class="form-select" required>
<option value="Paid">Admission Paid</option>
<option value="Unpaid">Admission Unpaid</option>
</select>
</div>
<div class="col-md-1">
<select name="monthly_status" class="form-select" required>
<option value="Paid">Monthly Paid</option>
<option value="Unpaid">Monthly Unpaid</option>
</select>
</div>
<div class="col-md-1"><button type="submit" class="btn btn-primary w-100">Add</button></div>
</form>

<table class="table table-striped table-hover">
<thead class="table-dark">
<tr>
<th>Serial No</th><th>Name</th><th>Class</th><th>Admission Fee</th><th>Admission Status</th>
<th>Monthly Fee</th><th>Monthly Status</th><th>Total Fee</th>
</tr>
</thead>
<tbody>
{% for student in students %}
<tr>
<td>{{ loop.index }}</td><td>{{ student.name }}</td><td>{{ student.class }}</td>
<td>{{ student.admission }}</td><td>{{ student.admission_status }}</td>
<td>{{ student.monthly }}</td><td>{{ student.monthly_status }}</td><td>{{ student.total_fee }}</td>
</tr>
{% endfor %}
</tbody>
</table>

<div class="total-box">
Total Fee of All Students: {{ total_fee_all }}
</div>
</div>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form['name']
        s_class = request.form['class']
        admission = request.form['admission']
        monthly = request.form['monthly']
        admission_status = request.form['admission_status']
        monthly_status = request.form['monthly_status']

        try:
            admission = float(admission)
            monthly = float(monthly)
        except ValueError:
            return "Invalid input"

        total_fee = admission + monthly
        students.append({
            'name': name, 'class': s_class, 'admission': admission,
            'monthly': monthly, 'admission_status': admission_status,
            'monthly_status': monthly_status, 'total_fee': total_fee
        })
        return redirect(url_for('index'))

    total_fee_all = sum(student['total_fee'] for student in students)
    return render_template_string(html_template, students=students, total_fee_all=total_fee_all)

def start_flask():
    app.run(debug=False, port=5000)

if __name__ == '__main__':
    t = threading.Thread(target=start_flask)
    t.daemon = True
    t.start()
    # Open window with webview
    webview.create_window("Student Management System", "http://127.0.0.1:5000", width=1000, height=600)
    webview.start()
