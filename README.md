# AWS Flask RDS Deployment Project

A cloud-based Python Flask application deployed on AWS EC2 and connected with AWS RDS MySQL database.

---

# Project Overview

This project demonstrates how to deploy a Flask web application on an AWS EC2 Ubuntu server and connect it to an AWS RDS MySQL database.

The application verifies database connectivity and displays a successful connection message in the browser.

---

# AWS Services Used

- AWS EC2
- AWS RDS (MySQL)
- Security Groups
- VPC Networking

---

# Technologies Used

- Python
- Flask
- PyMySQL
- Linux (Ubuntu)
- Git & GitHub

---

# Architecture Diagram

![Architecture](architecture-diagram.png)

---

# Project Structure

```text
aws-flask-deployment/
│
├── app.py
├── README.md
├── requirements.txt
├── architecture-diagram.png
│
└── screenshots/
    ├── ec2-instance.png
    ├── rds-database.png
    ├── terminal-setup.png
    ├── flask-app-code.png
    └── browser-output.png
```

---

# Setup Steps

## 1. Launch EC2 Instance

- Create Ubuntu EC2 instance
- Allow ports:
  - 22 (SSH)
  - 5000 (Flask App)

## 2. Install Required Packages

```bash
sudo apt update
sudo apt install python3-pip -y
```

## 3. Install Python Dependencies

```bash
pip3 install flask pymysql --break-system-packages
```

## 4. Create AWS RDS Database

- Create MySQL RDS instance
- Configure username and password
- Allow EC2 security group access

## 5. Run Flask Application

```bash
python3 app.py
```

## 6. Open Browser

```text
http://YOUR_PUBLIC_IP:5000
```

---

# Screenshots

## EC2 Instance

![EC2](screenshots/ec2-instance.png)

## RDS Database

![RDS](screenshots/rds-database.png)

## Terminal Setup

![Terminal](screenshots/terminal-setup.png)

## Flask App Code

![Code](screenshots/flask-app-code.png)

## Browser Output

![Output](screenshots/browser-output.png)

---

# requirements.txt

```txt
Flask
PyMySQL
```

---

# Future Improvements

- Use environment variables for credentials
- Deploy using Docker
- Configure Nginx & Gunicorn
- Add CI/CD pipeline
- Add HTTPS using Load Balancer

---

# Author

Mohammed Maaz

```

```
