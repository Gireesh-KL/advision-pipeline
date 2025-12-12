pipeline {
  agent any

  environment {
    // artifact base folder on the Windows agent (requirement: archive to /tmp/advision-logs).
    // On Windows we will use C:\tmp\advision-logs as the equivalent.
    EXTERNAL_LOG_DIR = "C:\\tmp\\advision-logs"
  }

  stages {
    stage('init') {
      steps {
        checkout scm

        script {
          // Pre-check: confirm Python3 availability
          def pyFound = false
          try {
            // try python
            def out = bat(returnStdout: true, script: 'python --version').trim()
            echo "python detected: ${out}"
            pyFound = true
          } catch (e) {
            echo "python not on PATH as 'python', trying 'python3'..."
            try {
              def out2 = bat(returnStdout: true, script: 'python3 --version').trim()
              echo "python3 detected: ${out2}"
              pyFound = true
            } catch (e2) {
              error "Python3 not found. Install Python 3 and add it to PATH on the Jenkins agent."
            }
          }
        }
      }
    }

    stage('test') {
      steps {
        script {
          // ensure output folder exists
          bat 'if not exist output mkdir output'

          // run unit tests using unittest module
          // Output test results to output/test_results.txt (so we archive later)
          bat 'python -m unittest discover -v > output\\test_results.txt 2>&1 || exit /b %ERRORLEVEL%'
        }
      }
      // mark pipeline failed if tests fail (bat returns nonzero will fail)
    }

    stage('verify') {
      steps {
        script {
          // Example: run a small verification: run scoring on sample_input.json -> create output file
          bat '''
            @echo off
            if exist output\\verification_output.txt del output\\verification_output.txt
            python -c "import json, ad_scoring as a, sys; inp=json.load(open('sample_input.json')); out=a.score_batch(inp); open('output\\\\verification_output.txt','w').write(str(out))"
            type output\\verification_output.txt
          '''
        }
      }
    }

    stage('publish') {
      steps {
        script {
          // Make timestamped artifact zip in workspace
          def ts = new Date().format("yyyyMMdd-HHmmss")
          def artifactName = "advision-${ts}.zip"

          // compress the output folder into artifactName using powershell Compress-Archive
          bat "powershell -Command \"if (Test-Path '${artifactName}') { Remove-Item '${artifactName}' -Force }; Compress-Archive -Path output\\* -DestinationPath '${artifactName}' -Force\""

          // ensure external log dir exists (C:\tmp\advision-logs)
          bat "powershell -Command \"New-Item -ItemType Directory -Force -Path '${EXTERNAL_LOG_DIR}' | Out-Null\""

          // copy the artifact to external dir with timestamped name
          bat "copy /Y \"${artifactName}\" \"${EXTERNAL_LOG_DIR}\\\\\""

          // Archive the zip into Jenkins build artifacts (also fingerprints)
          archiveArtifacts artifacts: "${artifactName}", fingerprint: true

          echo "Artifact ${artifactName} copied to ${EXTERNAL_LOG_DIR}"
        }
      }
    }
  }

  post {
    always {
      // Always publish the test log as pipeline console artifact too (if present)
      archiveArtifacts allowEmptyArchive: true, artifacts: 'output/**'
    }
  }
}
