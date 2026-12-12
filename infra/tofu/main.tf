terraform {
  required_providers {
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.35"
    }
  }
}

provider "kubernetes" {
  config_path = "~/.kube/config"
}

resource "kubernetes_namespace" "ai_platform" {
  metadata {
    name = "ai-platform"
    labels = {
      managed-by = "opentofu"
    }
  }
}

resource "kubernetes_resource_quota" "platform_quota" {
  metadata {
    name      = "ai-platform-quota"
    namespace = kubernetes_namespace.ai_platform.metadata[0].name
  }

  spec {
    hard = {
      "requests.cpu"    = "3"
      "requests.memory" = "6Gi"
      "limits.cpu"      = "4"
      "limits.memory"   = "8Gi"
      "pods"            = "20"
    }
  }
}
