from flask import Flask
import pymysql

app = Flask(__name__)

@app.route('/')
def home():
    try:
        connection = pymysql.connect(
            host='YOUR_RDS_ENDPOINT',
            user='YOUR_DB_USERNAME',
            password='YOUR_DB_PASSWORD',
            database='mysql'
        )

        return "Connected to AWS RDS Successfully!"

    except Exception as e:
        return f"Database Connection Failed: {e}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)