.PHONY: venv
venv:
	pyenv activate quis-process-images  || pyenv virtualenv system quis-process-images 

.PHONY: bootstrap
bootstrap: 
	uv pip install -r requirements.txt

.PHONY: process
process: bootstrap
	python process_images.py
