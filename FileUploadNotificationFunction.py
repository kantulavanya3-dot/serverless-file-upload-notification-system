import os
import urllib.parse
from datetime import datetime, timezone

import boto3

REGION = os.environ['AWS_REGION']
TOPIC_NAME = 'FileUploadNotification'

sns = boto3.client('sns', region_name=REGION)


def lambda_handler(event, context):
    account_id = context.invoked_function_arn.split(':')[4]
    topic_arn = f'arn:aws:sns:{REGION}:{account_id}:{TOPIC_NAME}'

    for record in event['Records']:
        bucket_name = record['s3']['bucket']['name']
        file_name = urllib.parse.unquote_plus(record['s3']['object']['key'])
        file_size = record['s3']['object']['size']
        upload_time = datetime.now(timezone.utc).isoformat()

        sns.publish(
            TopicArn=topic_arn,
            Subject='New File Upload Notification',
            Message=(
                'New File Uploaded!\n\n'
                f'Bucket Name: {bucket_name}\n'
                f'File Name: {file_name}\n'
                f'File Size: {file_size} bytes\n'
                f'Upload Time: {upload_time}\n\n'
                'Your file upload was successful.'
            ),
        )

    return {'statusCode': 200}
