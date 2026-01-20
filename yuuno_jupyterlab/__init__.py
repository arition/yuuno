
from ._version import __version__

# The JupyterLab frontend assets are installed via `data_files` into
# `share/jupyter/labextensions` (see setup.py). We intentionally do not expose
# `_jupyter_labextension_paths()` here because this package does not ship a
# `labextension/` directory inside site-packages.



from .handlers import setup_handlers


def _jupyter_server_extension_points():
    return [{
        "module": "yuuno_jupyterlab"
    }]


def _load_jupyter_server_extension(server_app):
    """Registers the API handler to receive HTTP requests from the frontend extension.

    Parameters
    ----------
    server_app: jupyterlab.labapp.LabApp
        JupyterLab application instance
    """
    from yuuno.yuuno import Yuuno
    from yuuno_jupyterlab.environment import YuunoJupyterLabEnvironment

    yuuno = Yuuno.instance(parent=server_app)
    yuuno.environment = YuunoJupyterLabEnvironment(parent=yuuno, server=server_app)
    yuuno.start()

    setup_handlers(server_app.web_app)
    server_app.log.info("Registered YuunoLab extension at URL path /yuuno-jupyterlab")

# For backward compatibility with notebook server - useful for Binder/JupyterHub
load_jupyter_server_extension = _load_jupyter_server_extension

