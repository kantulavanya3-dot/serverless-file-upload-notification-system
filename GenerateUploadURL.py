import json
import os
import re

import boto3
from botocore.config import Config

REGION = os.environ['AWS_REGION']

s3 = boto3.client(
    's3',
    region_name=REGION,
    endpoint_url=f'https://s3.{REGION}.amazonaws.com',
    config=Config(signature_version='s3v4', s3={'addressing_style': 'virtual'}),
)


def reply(code, body):
    return {
        'statusCode': code,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*',
        },
        'body': json.dumps(body),
    }


def lambda_handler(event, context):
    try:
        name = str(json.loads(event['body'])['fileName'])
    except (KeyError, TypeError, ValueError):
        return reply(400, {'error': 'fileName is required'})

    safe_name = re.sub(r'[^A-Za-z0-9._() -]', '_', name)[-100:]
    upload_url = s3.generate_presigned_url(
        'put_object',
        Params={'Bucket': os.environ['BUCKET_NAME'], 'Key': safe_name},
        ExpiresIn=300,
    )
    return reply(200, {'uploadUrl': upload_url})
