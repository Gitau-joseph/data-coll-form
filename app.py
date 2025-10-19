from flask import Flask, request, render_template_string
import csv
import os

app = Flask(__name__)

# We’ll use HTML written inside Python (so no separate HTML files)
from flask import Flask, request, render_template_string
import csv
import os

app = Flask(__name__)

# We’ll use HTML written inside Python (so no separate HTML files)
html_form = """
<!DOCTYPE html>
<html>
  <head>
    <title>ABED-Banks Ltd.</title>
    <style>
      body {
        font-family: Arial;
        background: #eef2f3;
        display: flex;
        justify-content: center;
        align-items: center;
        height: 100vh;
        margin: 0;
      }
      .form-container {
        background: white;
        padding: 30px;
        border-radius: 10px;
        width: 350px;
        box-shadow: 0 0 10px rgba(0,0,0,0.1);
      }
      h2 {
        color: #007bff;
        text-align: center;
      }
      input, select, textarea {
        width: 100%;
        margin-bottom: 15px;
        padding: 8px;
        border: 1px solid #ccc;
        border-radius: 5px;
      }
      button {
        background: #007bff;
        color: white;
        padding: 10px;
        border: none;
        border-radius: 5px;
        width: 100%;
        cursor: pointer;
      }
      button:hover {
        background: #0056b3;
      }
    </style>
  </head>
  <body>
    <div class="form-container">
      <h2>Loan Application Form32(S-002)</h2>
      <form method="post" action="/submit">
        <label>Full Name:</label><br>
        <input name="name" required><br>

        <label>Email Address:</label><br>
        <input type="email" name="email" required><br>

        <label>Phone Number:</label><br>
        <input name="phone" type="tel" required><br>

        <label>Gender:</label><br>
        <select name="gender">
          <option>Male</option>
          <option>Female</option>
          <option>Other</option>
        </select><br>

        <label>Age:</label><br>
        <input name="age" type="number"><br>

        <label>Comment / Message:</label><br>
        <textarea name="message"></textarea><br>

        <button type="submit">Submit</button>
      </form>
    </div>
  </body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(html_form)

@app.route('/submit', methods=['POST'])
def submit():
    # collect data
    name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']
    gender = request.form['gender']
    age = request.form['age']
    message = request.form['message']
    # check if CSV file exists
    file_exists = os.path.isfile('data.csv')
    with open('data.csv', mode='a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(['Name', 'Email', 'Phone', 'Gender', 'Age', 'Message'])
        writer.writerow([name, email, phone, gender, age, message])

    return "<h3>Thank you! Your data was saved successfully.</h3><a href='/'>Go back</a>"
@app.after_request
def skip_ngrok_warning(response):   
    response.headers["ngrok-skip-browser-warning"] = "true"
    return response

if __name__ == '__main__':
    app.run(debug=True)