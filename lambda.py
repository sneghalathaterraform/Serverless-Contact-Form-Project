import json
import boto3
import os

ses = boto3.client('ses')

def lambda_handler(event, context):

    # Handle CORS preflight
    if event.get('requestContext', {}).get('http', {}).get('method') == 'OPTIONS':
        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Headers': 'Content-Type',
                'Access-Control-Allow-Methods': 'OPTIONS,POST',
            },
            'body': ''
        }

    try:
        print("EVENT:", event)

        # HTTP API v2 sends body as a string, sometimes base64 encoded
        raw_body = event.get('body', '{}')
        if event.get('isBase64Encoded', False):
            import base64
            raw_body = base64.b64decode(raw_body).decode('utf-8')

        body = json.loads(raw_body)

        name = body['name']
        email = body['email']
        message = body['message']

        ses.send_email(
            Source=os.environ['SENDER_EMAIL'],
            Destination={
                'ToAddresses': [os.environ['RECIPIENT_EMAIL']]
            },
            Message={
                'Subject': {
                    'Data': f'Contact Form Message from {name}'
                },
                'Body': {
                    'Text': {
                        'Data': f'Name: {name}\nEmail: {email}\nMessage:\n{message}'
                    }
                }
            }
        )

        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Headers': 'Content-Type',
                'Access-Control-Allow-Methods': 'OPTIONS,POST',
                'Content-Type': 'application/json'
            },
            'body': json.dumps({'message': 'Message sent successfully'})
        }

    except Exception as e:
        print("ERROR:", str(e))
        return {
            'statusCode': 500,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Headers': 'Content-Type',
                'Access-Control-Allow-Methods': 'OPTIONS,POST',
                'Content-Type': 'application/json'
            },
            'body': json.dumps({'message': str(e)})
        }