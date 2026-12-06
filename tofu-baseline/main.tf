terraform {
  required_version = ">= 1.4.0"
}

resource "terraform_data" "baseline" {
  input = "iacm-baseline"
}

output "baseline" {
  value = terraform_data.baseline.output
}
