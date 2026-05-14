import json
from urllib.error import HTTPError
from urllib.request import Request, urlopen


class QdrantClient:
    def __init__(
        self,
        base_url: str,
        collection_name: str,
        api_key: str | None = None,
        timeout_seconds: int = 10,
    ) -> None:
        self._base_url = base_url.rstrip("/")
        self._collection_name = collection_name
        self._api_key = api_key
        self._timeout_seconds = timeout_seconds

    @property
    def collection_name(self) -> str:
        return self._collection_name

    def health_check(self) -> dict:
        return self._request("GET", "/")

    def collection_exists(self) -> bool:
        try:
            self._request("GET", f"/collections/{self._collection_name}")
        except HTTPError as exc:
            if exc.code == 404:
                return False
            raise
        return True

    def create_collection(self, vector_size: int = 1536, distance: str = "Cosine") -> dict:
        payload = {
            "vectors": {
                "size": vector_size,
                "distance": distance,
            }
        }
        return self._request(
            "PUT",
            f"/collections/{self._collection_name}",
            payload=payload,
        )

    def _request(self, method: str, path: str, payload: dict | None = None) -> dict:
        url = f"{self._base_url}{path}"
        data = None
        headers = {"Content-Type": "application/json"}
        if self._api_key:
            headers["api-key"] = self._api_key
        if payload is not None:
            data = json.dumps(payload).encode("utf-8")

        request = Request(url=url, data=data, headers=headers, method=method)
        with urlopen(request, timeout=self._timeout_seconds) as response:
            body = response.read()
            if not body:
                return {}
            return json.loads(body.decode("utf-8"))
