import requests


class ProjectsApi:
    def __init__(self, base_url, token):
        self.url = f"{base_url}/projects"
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}",
        }

    def create(self, body):
        return requests.post(
            self.url, json=body, headers=self.headers, timeout=10
        )

    def update(self, project_id, body):
        return requests.put(
            f"{self.url}/{project_id}",
            json=body, headers=self.headers, timeout=10,
        )

    def get(self, project_id):
        return requests.get(
            f"{self.url}/{project_id}", headers=self.headers, timeout=10
        )
