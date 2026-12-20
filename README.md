# Disaster Recovery Management System

## Project Overview
The Disaster Recovery Management System is a web-based application developed using Python and Flask. It provides automated backup and recovery operations to protect important data and restore it when required.

## Features
- Automated backup creation.
- Backup restoration.
- Backup history tracking.
- Latest backup information.
- System status monitoring.
- Backup and restore activity logging.
- Docker-based deployment.

## Technologies Used
- Python
- Flask
- HTML and CSS
- Docker
- Docker Compose
- Git and GitHub

## Project Structure
```text
Disaster-Recovery-System/
│
├── app/
│   ├── app.py
│   ├── backup.py
│   ├── restore.py
│   └── templates/
│       └── index.html
│
├── backups/
├── data/
├── logs/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## How to Run the Project

### Using Docker

1. Install Docker Desktop.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Execute:

```bash
docker compose build
docker compose up -d
```

5. Open your browser and visit:

```text
http://localhost:5001
```

## Backup and Recovery
1. Click **Create Backup** to create a ZIP backup.
2. View the available backups in Backup History.
3. Click **Restore Backup** to restore the latest backup.
4. Check the logs folder for backup and restoration records.

## Project Objective
To provide a simple and reliable solution for data backup, recovery and disaster management.

## Author
Rohith G.

## Repository
https://github.com/Rohith5462/Disaster-Recovery-System

## Application Dashboard
![Disaster Recovery Dashboard](screenshots/dashboard.png)

Testing automatic Jenkins build using GitHub Webhook.
