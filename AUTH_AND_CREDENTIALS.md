# ShipBob Connector — Auth & Credentials Standard

**Compliance:** AUTH_AND_CREDENTIALS_STANDARD.md (B1–B10)

## Схема аутентификации
- **Метод:** Personal Access Token / OAuth 2.0 Bearer Token
- **Хранение:** Секреты сохраняются изолированно в хранилище секретов платформы Imperal.
- **Валидация:** При сохранении ключа выполняется тестовый запрос `GET /1.0/channel`.
- **Отключение:** Удаление локальных ключей без воздействия на аккаунт вендора.
