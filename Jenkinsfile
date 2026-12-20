
pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
    }

    stages {
        stage('Checkout') {
            stage('Checkout') {
    steps {
        checkout scm
        echo 'Source code downloaded successfully!'
    }
}
            steps {
                deleteDir()
                checkout scm
                echo 'GitHub checkout successful!'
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
            echo 'Disaster Recovery Pipeline Successful!'
        }

        failure {
            echo 'Pipeline failed. Check Console Output.'
        }
    }
}
