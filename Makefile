include .env
export

DC = docker-compose
LOGS = docker logs
APP_FILE = docker_compose/app.yaml
ENV = --env-file .env
APP_CONTAINER ?= $(GENERAL_TITLE)

.PHONY: app
app:
	${DC} -f ${APP_FILE} --env-file .env up --build -d

.PHONY: app-down
app-down:
	${DC} -f ${APP_FILE} down

.PHONY: app-logs
app-logs:
	${LOGS} ${APP_CONTAINER} -f

.PHONY: test
test:
	pytest -v -s

.PHONY: test-unit
test-unit:
	pytest -v -s src/tests/unit/

.PHONY: test-integration
test-integration:
	pytest -v -s src/tests/integration/