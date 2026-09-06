# ShipBob Connector — Connector Discovery

**Category:** C46. Warehouse & 3PL Logistics Management  
**Vendor:** ShipBob  
**Official Website:** https://www.shipbob.com

## 1. Официальный API
- **Базовый URL API:** `https://api.shipbob.com/1.0`
- **Поддерживаемая модель авторизации:** Personal Access Token / OAuth 2.0 Bearer Token

## 2. Архитектура сущностей
- Ключевые ресурсы платформы ShipBob:
  - заказы покупателей (/order)
  - складские остатки (/inventory)
  - возвратные накладные (/return)
  - склады (/fulfillment-center)

## 3. Требования к отказоустойчивости и безопасности
- Соблюдение вендорных лимитов запросов (Rate Limiting) с экспоненциальной задержкой.
- Строгая валидация Pydantic-схем на входе и выходе каждого запроса.
- Тестовая точка проверки подключения: `GET /1.0/channel`.
