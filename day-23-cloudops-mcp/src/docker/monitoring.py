from src.docker.docker_client import get_docker_client


def list_containers():
    """Retrieve all Docker containers."""

    client = get_docker_client()

    if not client:
        return {"error": "Docker connection failed"}

    containers = []

    for container in client.containers.list(all=True):

        containers.append({
            "id": container.short_id,
            "name": container.name,
            "status": container.status,
            "image": container.image.tags
        })

    return containers


def inspect_container(container_name):
    """Retrieve detailed container information."""

    client = get_docker_client()

    if not client:
        return {"error": "Docker connection failed"}

    try:
        container = client.containers.get(container_name)
        details = container.attrs

        return {
            "name": container.name,
            "status": container.status,
            "image": details["Config"]["Image"],
            "created": details["Created"],
            "restart_count": details["RestartCount"],
            "network_mode": details["HostConfig"]["NetworkMode"]
        }

    except Exception as e:
        return {"error": str(e)}


def get_container_logs(container_name, tail=50):
    """Retrieve recent container logs."""

    client = get_docker_client()

    if not client:
        return {"error": "Docker connection failed"}

    try:
        container = client.containers.get(container_name)

        logs = container.logs(
            tail=tail,
            timestamps=True
        ).decode("utf-8", errors="replace")

        return {
            "container": container_name,
            "logs": logs
        }

    except Exception as e:
        return {"error": str(e)}


def get_container_stats(container_name):
    """Retrieve CPU and memory statistics."""

    client = get_docker_client()

    if not client:
        return {"error": "Docker connection failed"}

    try:
        container = client.containers.get(container_name)

        if container.status != "running":
            return {
                "error": "Container is not running",
                "status": container.status
            }

        stats = container.stats(stream=False)

        cpu_delta = (
            stats["cpu_stats"]["cpu_usage"]["total_usage"]
            - stats["precpu_stats"]["cpu_usage"]["total_usage"]
        )

        system_delta = (
            stats["cpu_stats"]["system_cpu_usage"]
            - stats["precpu_stats"]["system_cpu_usage"]
        )

        online_cpus = stats["cpu_stats"].get(
            "online_cpus",
            len(stats["cpu_stats"]["cpu_usage"].get("percpu_usage", []))
        )

        cpu_percent = 0.0

        if system_delta > 0 and cpu_delta >= 0:
            cpu_percent = (
                cpu_delta / system_delta
            ) * online_cpus * 100

        memory_usage = stats["memory_stats"].get("usage", 0)
        memory_limit = stats["memory_stats"].get("limit", 0)

        memory_percent = (
            (memory_usage / memory_limit) * 100
            if memory_limit else 0
        )

        return {
            "container": container_name,
            "cpu_percent": round(cpu_percent, 2),
            "memory_usage_mb": round(memory_usage / (1024 ** 2), 2),
            "memory_limit_mb": round(memory_limit / (1024 ** 2), 2),
            "memory_percent": round(memory_percent, 2)
        }

    except Exception as e:
        return {"error": str(e)}


def get_container_health(container_name):
    """Retrieve Docker container health status."""

    client = get_docker_client()

    if not client:
        return {"error": "Docker connection failed"}

    try:
        container = client.containers.get(container_name)

        health = container.attrs["State"].get("Health")

        if health is None:
            return {
                "container": container_name,
                "health": "not_configured",
                "status": container.status
            }

        return {
            "container": container_name,
            "health": health["Status"],
            "status": container.status
        }

    except Exception as e:
        return {"error": str(e)}