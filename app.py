from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        # Handle form submission
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        print(f"Name: {name}, Email: {email}, Message: {message}")
        # You can add code here to save the data or send an email
        return "Thank you for your message!"
    return render_template('index.html') # Or a separate contact.html

if __name__ == '__main__':
    app.run(debug=True)