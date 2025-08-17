.PHONY: test
test:
	pytest -v -s

.PHONY: test-unit
test-unit:
	pytest -v -s src/tests/unit/