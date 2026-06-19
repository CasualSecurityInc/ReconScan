from importlib import resources

__version__ = "0.1.0"


def data_dir():
	return str(resources.files("reconscan") / "data")
