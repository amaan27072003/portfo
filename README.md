My Personal Portfolio Website
Description
This is a personal portfolio website built using Python, Flask, HTML, and CSS. The site features a clean and modern neomorphic design, showcasing a personal introduction and a section for projects. A fully functional contact form allows visitors to send messages, which are logged to the console. The entire application is responsive and provides a strong foundation for a professional online presence.

Features
Neomorphic Design: A modern, soft UI style with subtle shadows and colors.

Homepage: A clear landing page with a bio and a section for showcasing personal projects.

Contact Form: A functional form for visitors to send messages.

Flask Routing: A basic Flask application setup with multiple routes for different pages or functionalities.

Responsive Layout: The design adapts gracefully to various screen sizes, from mobile to desktop.

Install dependencies:

pip install Flask

Run the application:

python app.py

The application will now be running on http://127.0.0.1:5000/.

File Structure
The project is organized into the following directories and files:

portfolio_project/
├── app.py
├── templates/
│   └── index.html
└── static/
    └── style.css

app.py: The main Flask application file that handles routing and logic.

templates/: A folder containing the HTML template files.

static/: A folder for static assets like CSS, JavaScript, and images.

Usage
Navigate to the homepage to view the portfolio (/).

Fill out the contact form and click "Send". The message details will be printed to your terminal.

Technologies Used
Backend: Python, Flask

Frontend: HTML5, CSS3