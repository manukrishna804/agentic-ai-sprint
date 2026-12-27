from src.docker.monitoring import (
    list_containers,
    inspect_container,
    get_container_logs,
    get_container_stats,
    get_container_health
)


if __name__ == "__main__":

    print("\n===== CONTAINER LIST =====")
    print(list_containers())

    # Use one of your existing containers for read-only testing.
    container_name = "geneguard-backend"

    print("\n===== CONTAINER INSPECTION =====")
    print(inspect_container(container_name))

    print("\n===== CONTAINER LOGS =====")
    print(get_container_logs(container_name))

    print("\n===== CONTAINER STATISTICS =====")
    print(get_container_stats(container_name))

    print("\n===== CONTAINER HEALTH =====")
    print(get_container_health(container_name))