
pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                echo 'Source code downloaded successfully!'
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Docker image...'
                sh 'docker build -t disaster-recovery-system .'
            }
        }

        stage('Verify Docker Image') {
            steps {
                sh 'docker images disaster-recovery-system'
                echo 'Docker image verification completed!'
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
