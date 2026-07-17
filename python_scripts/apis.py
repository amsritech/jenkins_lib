#ec2 isntance describe
import boto3
def describe_ec2_instances():
    ec2 = boto3.client('ec2')
    response = ec2.describe_instances()
    return response

if __name__ == "__main__":
    print(describe_ec2_instances())

















    