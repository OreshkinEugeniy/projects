# Effective Mobile — nginx -> backend (Docker Compose)

## Требования
- Docker
- Docker Compose

## Запуск
```bash
docker compose up --build -d
```

##Статус контейнеров (healthcheck)
```bash
docker compose ps
```

##Проверка работоспособности
```bash
docker compose up --build -d
docker compose ps
curl http://localhost
docker compose logs -f
```

##Ожидаемый ответ:
```
Hello from Effective Mobile!
```

##Остановка
```bash
docker compose down
```

# краткое описание архитектуры

Пользователь обращается к nginx на порту 80 (порт опубликован на хост).
Nginx проксирует запросы по docker-сети на backend, который слушает порт 8080 (порт НЕ опубликован наружу).

ASCII-схема:
[ user ] -> http://localhost:80
 -> [ nginx container ] -> http://backend:8080
 -> [ backend container ]

Использованные технологии

Python http.server

Nginx (официальный образ)

Docker / Docker Compose
