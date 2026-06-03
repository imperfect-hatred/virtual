# ER-диаграмма — «Банкетам.Нет»

## Сущности

| Таблица | Описание |
|---------|----------|
| **User** | Зарегистрированный пользователь (логин, пароль, ФИО, телефон, e-mail) |
| **BookingRequest** | Заявка на бронирование помещения |
| **Review** | Отзыв о проведённом банкете (один на заявку) |

## Связи

```mermaid
erDiagram
    User ||--o{ BookingRequest : "создаёт"
    BookingRequest ||--o| Review : "имеет"

    User {
        int id PK
        string username UK
        string password
        string fio
        string phone
        string email UK
    }

    BookingRequest {
        int id PK
        int user_id FK
        string room_type
        date banquet_date
        string payment_method
        string status
        datetime created_at
    }

    Review {
        int id PK
        int request_id FK UK
        text text
        datetime created_at
    }
```

## Статусы заявки

- `new` — Новая (по умолчанию)
- `assigned` — Банкет назначен
- `completed` — Банкет завершен

## Типы помещений

`hall`, `restaurant`, `summer_veranda`, `closed_veranda`
