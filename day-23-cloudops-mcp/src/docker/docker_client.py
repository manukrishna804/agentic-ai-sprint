import docker

from functools import lru_cache


@lru_cache(maxsize=1)
def get_docker_client():
    """
    Create and reuse a single Docker client connection.
    """

    try:
        client = docker.from_env()

        client.ping()

        print("Successfully connected to Docker!")

        return client

    except docker.errors.DockerException as e:

        print(f"Docker connection failed: {e}")

        return None


if __name__ == "__main__":

    client = get_docker_client()

    if client:

        print("Docker version:", client.version()["Version"])

        print("\nExisting containers:")

        for container in client.containers.list(all=True):

            print(
                f"Name: {container.name} | "
                f"Status: {container.status}"
            )