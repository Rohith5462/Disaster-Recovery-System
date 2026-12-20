
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Starting Disaster Recovery CI Pipeline'
            }
        }

        stage('Project Validation') {
            steps {
                echo 'Checking project files'
                sh 'test -f app/app.py'
                sh 'test -f app/backup.py'
                sh 'test -f app/restore.py'
                sh 'test -f Dockerfile'
                sh 'test -f docker-compose.yml'
            }
        }

        stage('Build Information') {
            steps {
                echo 'Project validation completed'
                sh 'pwd'
                sh 'ls -la'
            }
        }
    }

    post {
        success {
            echo 'Disaster Recovery CI Pipeline Successful!'
        }
        failure {
            echo 'Pipeline Failed!'
        }
    }
}
