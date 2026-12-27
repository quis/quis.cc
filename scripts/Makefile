.PHONY: venv
venv:
	pyenv activate quis-process-images  || pyenv virtualenv system quis-process-images 

.PHONY: bootstrap
bootstrap: venv
	uv pip install -r requirements.txt
