
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Starting Disaster Recovery Pipeline'
            }
        }

        stage('Project Validation') {
            steps {
                sh 'test -f app/app.py'
                sh 'test -f app/backup.py'
                sh 'test -f app/restore.py'
                sh 'test -f Dockerfile'
                sh 'test -f docker-compose.yml'
                echo 'Project files verified!'
            }
        }

        stage('Python Validation') {
            steps {
                sh 'python3 --version'
                sh 'python3 -m py_compile app/app.py app/backup.py app/restore.py'
                echo 'Python validation successful!'
            }
        }

        stage('Docker Build') {
            steps {
                sh 'docker build -t disaster-recovery-system:latest .'
                echo 'Docker image built successfully!'
            }
        }
    }

    post {
        success {
            echo 'Disaster Recovery CI/CD Pipeline Successful!'
        }

        failure {
            echo 'Pipeline failed. Check Console Output.'
        }
    }
}
