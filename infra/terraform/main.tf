
terraform {
  required_version = ">= 0.13"
}
resource "random_pet" "hello" {
  length = 2
}
output "hello_world" {
  value = "this does nothing but outputs ${random_pet.hello.id}"
}
