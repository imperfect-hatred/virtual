# ER-диаграмма (Учусь.РФ)

```mermaid
erDiagram
    User {
        int id PK
        string username "Логин (unique)"
        string fio
        string phone
        string email "E-mail (unique)"
    }

    CourseRequest {
        int id PK
        string course_kind
        date start_date
        string payment_method
        string status
        datetime created_at
        int user_id FK
    }

    Review {
        int id PK
        int request_id FK "OneToOne -> CourseRequest"
        text text "Текст отзыва"
        datetime created_at
    }

    User ||--o{ CourseRequest : "подаёт заявки"
    CourseRequest ||--|| Review : "отзыв"
```

