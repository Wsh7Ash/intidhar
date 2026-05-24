PYTHON ?= python
UI_DIR := apps/eoc-dashboard

.PHONY: test demo ui-check

test:
	$(PYTHON) -m unittest discover -s tests -v

ui-check:
	node --check $(UI_DIR)/app.js

demo:
	$(PYTHON) services/api/app.py
