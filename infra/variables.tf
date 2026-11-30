variable "aws_region" {
  description = "AWS region for LocalStack resources"
  type        = string
  default     = "us-east-1"
}

variable "s3_bucket" {
  description = "Bucket for uploaded source PDFs"
  type        = string
  default     = "serverless-rag-docs"
}

variable "dynamodb_table" {
  description = "Table for ingestion metadata"
  type        = string
  default     = "rag-document-metadata"
}
