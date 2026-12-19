terraform {
  required_providers {
    aws = { source = "hashicorp/aws", version = "~> 5.0" }
  }
}
provider "aws" { region = "ap-south-1" }
resource "aws_ecs_cluster" "shop" { name = "shoppulse-lab" }
resource "aws_ecr_repository" "shop" {
  name = "shoppulse-lab"
  image_tag_mutability = "IMMUTABLE"
  image_scanning_configuration { scan_on_push = true }
}
resource "aws_cloudwatch_log_group" "shop" {
  name = "/ecs/shoppulse-lab"
  retention_in_days = 7
}
