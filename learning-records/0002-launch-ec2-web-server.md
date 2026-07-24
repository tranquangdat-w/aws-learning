# Learning Record 0002: Launching an EC2 Web Server

## Date

<!-- Fill in date -->

## What Was Learned

- EC2 instances are created through the Launch Instance wizard in the Management Console
- AMI = Amazon Machine Image (OS template); Amazon Linux is a solid default
- Instance type t2.micro = 1 vCPU + 1 GiB memory + Free Tier eligible
- Key pair = public key (on instance) + private key (kept by user) for SSH
- Network settings must allow HTTP traffic for a public web server
- Storage uses EBS (Elastic Block Store); 8 GB gp3 is a common starting point
- User Data runs a script at first launch to bootstrap software (e.g., Nginx)
- After launch, the Public IP address is used to verify the web server in a browser

## Key Insight

User Data is a one-time bootstrap mechanism. It automates setup before you ever log in, making instances reproducible. Combine it with the right AMI and instance type, and you can spin up identical web servers in seconds.

## Questions / Areas for Follow-Up

- How do Security Groups actually work under the hood?
- What are the differences between EBS volume types (gp2, gp3, io1, io2)?
- How do you connect via SSH using the key pair?
- Can User Data be used with the CLI and SDK too?

## Related Lessons

- [Lesson 1: AWS Interaction Methods](../lessons/0001-aws-interaction-methods.html)
- [Lesson 2: Launching an EC2 Web Server](../lessons/0002-launch-ec2-web-server.html)
