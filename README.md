# Serverless File Upload Notification System

Files uploaded to Amazon S3 trigger an email notification, with no servers to manage.

**Author:** Kantu Lavanya

## Architecture

    Browser -> API Gateway -> GenerateUploadURL (Lambda) -> presigned URL
    Browser -> S3 -> FileUploadNotificationFunction (Lambda) -> SNS -> Email

## Services used

Amazon S3, AWS Lambda (Python), Amazon SNS, API Gateway (HTTP API), IAM

## Setup

1. Create an S3 bucket with `serverless-file-upload` in its name and paste `config/s3-cors.json` under Permissions > CORS.
2. Create an SNS topic called `FileUploadNotification`, add an email subscription and confirm it.
3. Create both Lambda functions (Python) from the `lambda` folder. Give GenerateUploadURL an environment variable `BUCKET_NAME` set to your bucket. Add the matching statement from `config/iam-policy.json` to each function's role.
4. Add an S3 event notification (all object create events) to FileUploadNotificationFunction.
5. In the HTTP API, add the route `POST /upload-url` to GenerateUploadURL.
6. Open `index.html`, paste your API invoke URL and upload a file.

## Screenshots

### Lambda function
![Lambda](screenshots/1-lambda-function.png)

### API Gateway stage
![API Gateway](screenshots/2-api-gateway.png)

### S3 bucket
![S3](screenshots/3-s3-bucket.png)

### SNS subscription
![Subscription](screenshots/4-sns-subscription.png)

### Email notification
![Email](screenshots/5-email-notification.png)

## Note

The upload endpoint has no authentication. This is a learning project.
