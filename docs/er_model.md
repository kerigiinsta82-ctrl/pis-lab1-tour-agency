# ER-модель «Туристическая фирма»

![ER-модель](er_model.png)

| Таблица | Ключи |
|---|---|
| `client` | PK `client_id` |
| `country` | PK `country_id` |
| `hotel` | PK `hotel_id`, FK `country_id` |
| `voucher` | PK `voucher_id`, FK `client_id`, FK `hotel_id` |
