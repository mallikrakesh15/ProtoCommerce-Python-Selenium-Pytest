
pipeline {

    agent any

    options {
        timestamps()
        skipDefaultCheckout(true)
    }

    stages {

        stage('Checkout') {
            steps {
                echo 'Checking out code from GitHub'
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                echo 'Installing Python dependencies'
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Clean Reports') {
            steps {
                echo 'Cleaning previous reports'
                bat 'python clean_reports.py'
            }
        }

        stage('Execute PyTest') {
            steps {
                script {
                    def testStatus = bat(
                        returnStatus: true,
                        script: 'python -m pytest'
                    )

                    env.PYTEST_EXIT_CODE = "${testStatus}"

                    echo "PyTest Exit Code: ${testStatus}"
                }
            }
        }
    }

    post {
        always {
            script {

                // Publish Allure Report
                if (fileExists('reports/allure-results')) {
                    allure([
                        includeProperties: false,
                        results: [[
                            path: 'reports/allure-results'
                        ]]
                    ])
                }

                // Publish PyTest HTML Report
                if (fileExists('reports/pytest-report/index.html')) {
                    publishHTML(target: [
                        allowMissing: true,
                        alwaysLinkToLastBuild: true,
                        keepAll: true,
                        reportDir: 'reports/pytest-report',
                        reportFiles: 'index.html',
                        reportName: 'PyTest HTML Report'
                    ])
                }

                // Preserve test execution status
                if (env.PYTEST_EXIT_CODE != null &&
                    env.PYTEST_EXIT_CODE != '0') {
                    currentBuild.result = 'FAILURE'
                }
            }

            archiveArtifacts(
                artifacts: 'reports/**/*,screenshots/**/*',
                allowEmptyArchive: true
            )
        }
    }
}
