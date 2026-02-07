terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0.1"
    }
  }
}

provider "docker" {
  host = "npipe:////./pipe/docker_engine"
}

resource "docker_network" "aiops_net" {
  name = "aiops-net"
}

# --- Database ---
resource "docker_image" "postgres" {
  name         = "postgres:15-alpine"
  keep_locally = false
}

resource "docker_container" "db" {
  image = docker_image.postgres.name
  name  = "aiops-db"
  hostname = "db"

  networks_advanced {
    name = docker_network.aiops_net.name
  }

  env = [
    "POSTGRES_PASSWORD=mysecretpassword",
    "POSTGRES_DB=aiops"
  ]

  ports {
    internal = 5432
    external = 5432
  }
}

# --- AI Log Analyzer (Python/Flask) ---
resource "docker_image" "python" {
  name         = "python:3.9-slim"
  keep_locally = false
}

resource "docker_container" "log_analyzer" {
  image = docker_image.python.name
  name  = "ai-log-analyzer"

  networks_advanced {
    name = docker_network.aiops_net.name
  }

  ports {
    internal = 5000
    external = 5000
  }

  # Mount the code from the host
  volumes {
    host_path      = abspath("${path.module}/../ai-log-analyzer")
    container_path = "/app"
  }

  working_dir = "/app"

  # Simple entrypoint to install deps and run (Not for production, good for dev)
  # using shell form to allow &&
  entrypoint = ["/bin/sh", "-c", "pip install -r requirements.txt && python app.py"]
}

# --- Resource Monitor (Go) ---
resource "docker_image" "golang" {
  name         = "golang:1.21-alpine"
  keep_locally = false
}

resource "docker_container" "resource_monitor" {
  image = docker_image.golang.name
  name  = "resource-monitor"

  networks_advanced {
    name = docker_network.aiops_net.name
  }

  ports {
    internal = 8080
    external = 8081 # Exposed on 8081 to avoid conflict with local dev
  }

  volumes {
    host_path      = abspath("${path.module}/../resource-monitor")
    container_path = "/app"
  }

  working_dir = "/app"

  # Go run requires downloading modules, which might take time on first run
  entrypoint = ["/bin/sh", "-c", "go mod tidy && go run main.go"]
}
