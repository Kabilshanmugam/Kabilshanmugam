terraform {
  required_providers {
    aws = { source = "hashicorp/aws", version = "~> 5.0" }
  }
}
provider "aws" { region = "ap-south-1" }
variable "instance_id" { type = string }
variable "email" { type = string }
resource "aws_sns_topic" "lab" { name = "portfolio-alerts" }
resource "aws_sns_topic_subscription" "email" {
  topic_arn = aws_sns_topic.lab.arn
  protocol = "email"
  endpoint = var.email
}
resource "aws_cloudwatch_metric_alarm" "cpu" {
  alarm_name = "portfolio-high-cpu"
  namespace = "AWS/EC2"
  metric_name = "CPUUtilization"
  dimensions = { InstanceId = var.instance_id }
  statistic = "Average"
  period = 300
  evaluation_periods = 2
  threshold = 80
  comparison_operator = "GreaterThanThreshold"
  alarm_actions = [aws_sns_topic.lab.arn]
  treat_missing_data = "missing"
}
