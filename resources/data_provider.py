
from json import load
from pathlib import Path
from copy import deepcopy
from dpath import merge, get

from logging import getLogger

log = getLogger(__name__)


class DataProvider:

    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)

        return cls._instance

    def __init__(self, resources_path: Path):
        if getattr(self, "_initialized", False):
            return

        self._data = {}
        self._load_resources(resources_path)
        self._initialized = True

    def _load_resources(self, resources_path: Path) -> None:

        try:
            path = Path(resources_path)
            for filepath in path.glob("**/*.json"):
                log.debug(f"Processing {filepath}")
                with open(filepath, "r") as file:
                    merge(self._data, load(file))

        except Exception as exception:
            log.error(exception)
            raise

    def get(self, path: str):
        """Return a copy of the requested data."""

        return deepcopy(
            get(self._data, path)
        )
