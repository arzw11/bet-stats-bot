include .env
export

DC = docker-compose
LOGS = docker logs
STORAGES = docker_compose/storages.yaml
ENV = --env-file .env

.PHONY: test
test:
	pytest -v -s

.PHONY: test-unit
test-unit:
	pytest -v -s src/tests/unit/

.PHONY: test-integration
test-integration:
	pytest -v -s src/tests/integration/