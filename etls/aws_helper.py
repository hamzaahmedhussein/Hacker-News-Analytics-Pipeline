import boto3
import configparser
import os

config = configparser.ConfigParser()
config.read('/opt/airflow/config/config.conf')

def connect_to_s3():
    try:
        s3 = boto3.client(
            's3',
            aws_access_key_id=config['aws']['aws_access_key_id'],
            aws_secret_access_key=config['aws']['aws_secret_access_key'],
            region_name=config['aws']['region']
        )
        return s3
    except Exception as e:
        print(f"Error connecting to AWS: {e}")
        return None

def upload_to_s3(file_obj, filename):
    s3 = connect_to_s3()
    if not s3: return
    
    bucket_name = config['aws']['bucket_name']
    
    # We upload to a 'raw' folder by default
    key = f"raw/{filename}"
    
    try:
        s3.put_object(Body=file_obj.getvalue(), Bucket=bucket_name, Key=key)
        print(f"Success! Uploaded to s3://{bucket_name}/{key}")
    except Exception as e:
        print(f"Failed to upload {filename}: {e}")