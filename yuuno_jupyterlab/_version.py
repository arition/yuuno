import json
from pathlib import Path
from importlib import metadata

__all__ = ["__version__"]

def _fetchVersion():
    HERE = Path(__file__).parent.resolve()

    # Dev / source tree: read from the JS package.json when available.
    for settings in [HERE / ".." / "packages" / "jupyterlab" / "package.json"]:
        try:
            with settings.open() as f:
                version = json.load(f)["version"]
                return (
                    version.replace("-alpha.", "a")
                    .replace("-beta.", "b")
                    .replace("-rc.", "rc")
                )
        except FileNotFoundError:
            pass

    # Installed package: fall back to the Python distribution version.
    # `yuuno_jupyterlab` is shipped as part of the `yuuno` distribution.
    try:
        return metadata.version("yuuno")
    except metadata.PackageNotFoundError:
        return "0+unknown"

__version__ = _fetchVersion()
