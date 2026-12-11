NAME      := ioc
COMPOSE   := docker compose
HOST_UID  := $(shell id -u)
HOST_GID  := $(shell id -g)
export HOST_UID HOST_GID

.DEFAULT_GOAL := help
.PHONY: help up down logs ps shell index re clean fclean

help: ## Liste les commandes
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN{FS=":.*?## "}{printf "  \033[36m%-8s\033[0m %s\n",$$1,$$2}'

up: ## Build et lance la stack (Ollama, pull des modèles, API + watcher)
	$(COMPOSE) up -d --build
	@echo "Dashboard : http://localhost:8000"

down: ## Arrête la stack (garde modèles et index)
	$(COMPOSE) down

logs: ## Suit les logs de tous les services
	$(COMPOSE) logs -f

ps: ## État des conteneurs
	$(COMPOSE) ps

shell: ## Shell dans le conteneur ioc
	$(COMPOSE) exec ioc bash

index: ## Indexation manuelle de la cible (demo/)
	$(COMPOSE) exec ioc python -m p1.index /target

re: down up ## Redémarre la stack

clean: ## Arrête et supprime l'index Chroma (garde les modèles)
	$(COMPOSE) down
	docker volume rm -f $(NAME)_chroma

fclean: ## Supprime tout : conteneurs, volumes (modèles + index), images locales
	$(COMPOSE) down -v --rmi local
