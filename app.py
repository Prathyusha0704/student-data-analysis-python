
from flask import Flask, render_template_string, send_from_directory
from pathlib import Path

app = Flask(__name__)

OUTPUT_DIR = Path(__file__).parent / "output"

@app.route("/")
def home():
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Student Data Analysis</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: #f4f6f9;
                text-align: center;
                padding: 20px;
            }
            h1 { color: #243b55; }
            .graph {
                background: white;
                margin: 25px auto;
                padding: 20px;
                border-radius: 10px;
                max-width: 850px;
            }
            img { width: 100%; height: auto; }
        </style>
    </head>
    <body>
        <h1>Student Data Analysis Dashboard</h1>

        <div class="graph">
            <h2>Marks Analysis</h2>
            <img src="/images/marks_graph.png">
        </div>

        <div class="graph">
            <h2>Department Analysis</h2>
            <img src="/images/department_graph.png">
        </div>

        <div class="graph">
            <h2>Marks Distribution</h2>
            <img src="/images/marks_distribution.png">
        </div>
    </body>
    </html>
    """)

@app.route("/images/<path:filename>")
def images(filename):
    return send_from_directory(OUTPUT_DIR, filename)
