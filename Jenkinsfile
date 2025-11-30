pipeline {
  agent any
  stages {
    stage('Checkout') { steps { checkout scm } }
    stage('Install') { steps { sh 'python -m pip install --upgrade pip'; sh 'pip install -r requirements.txt' } }
    stage('Test') { steps { sh 'pytest -q' } }
    stage('Build') { steps { sh 'docker build -t chatbot-app:ci .' } }
  }
}
