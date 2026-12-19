terraform {
  required_providers {
    aws = { source = "hashicorp/aws", version = "~> 5.0" }
  }
}
provider "aws" { region = "ap-south-1" }
variable "ami_id" { type = string }
resource "aws_vpc" "lab" { cidr_block = "10.10.0.0/16" }
resource "aws_subnet" "lab" {
  vpc_id = aws_vpc.lab.id
  cidr_block = "10.10.1.0/24"
}
resource "aws_security_group" "lab" {
  name = "portfolio-lab"
  vpc_id = aws_vpc.lab.id
}
resource "aws_instance" "lab" {
  ami = var.ami_id
  instance_type = "t3.micro"
  subnet_id = aws_subnet.lab.id
  vpc_security_group_ids = [aws_security_group.lab.id]
  associate_public_ip_address = false
  metadata_options { http_tokens = "required" }
}
