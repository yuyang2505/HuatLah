# 🗃️ Database Design

## Conventions

- Table names are plural and `snake_case`
- Primary keys are UUIDs
- Timestamps are `TIMESTAMPTZ`, stored in UTC
- Money is `NUMERIC(12,2)`, never float

## ER Diagram

```mermaid
erDiagram
    USERS ||--o{ EXPENSES : records
    USERS ||--o{ CATEGORIES : owns
    USERS ||--o{ PAYMENT_METHODS : owns
    CATEGORIES |o--o{ EXPENSES : classifies
    PAYMENT_METHODS |o--o{ EXPENSES : "paid with"
```

## Entities

### users

| Column | Type | Constraints | Notes |
|---|---|---|---|
| id | UUID | PK | |
| google_sub | VARCHAR(255) | UNIQUE, NOT NULL | Google's stable user ID |
| email | VARCHAR(320) | NOT NULL | |
| display_name | VARCHAR(100) | NOT NULL | |
| created_at | TIMESTAMPTZ | NOT NULL, default now() | |

### categories

| Column | Type | Constraints | Notes |
|---|---|---|---|
| id | UUID | PK | |
| user_id | UUID | FK → users.id, NOT NULL | |
| name | VARCHAR(50) | NOT NULL | e.g. Food |
| created_at | TIMESTAMPTZ | NOT NULL, default now() | |

**Unique:** (user_id, name)

### payment_methods

| Column | Type | Constraints | Notes |
|---|---|---|---|
| id | UUID | PK | |
| user_id | UUID | FK → users.id, NOT NULL | |
| name | VARCHAR(50) | NOT NULL | e.g. PayNow, Cash |
| created_at | TIMESTAMPTZ | NOT NULL, default now() | |

**Unique:** (user_id, name)

### expenses

| Column | Type | Constraints | Notes |
|---|---|---|---|
| id | UUID | PK | |
| user_id | UUID | FK → users.id, NOT NULL | |
| category_id | UUID | FK → categories.id, NULL | NULL = uncategorised |
| payment_method_id | UUID | FK → payment_methods.id, NULL | |
| amount | NUMERIC(12,2) | NOT NULL, CHECK (amount > 0) | |
| currency | CHAR(3) | NOT NULL, default 'SGD' | ISO 4217 |
| description | VARCHAR(255) | NULL | |
| expense_date | DATE | NOT NULL | When the money was spent |
| created_at | TIMESTAMPTZ | NOT NULL, default now() | |
| updated_at | TIMESTAMPTZ | NOT NULL, default now() | |

**Indexes:** (user_id, expense_date), (user_id, category_id)

## Delete Rules

| When deleted | Then |
|---|---|
| Category | Its expenses become uncategorised (SET NULL) |
| Payment method | Set to NULL on its expenses (SET NULL) |
| User | All their data is deleted (CASCADE) |

## Design Decisions

| Decision | Reason |
|---|---|
| Identify users by `google_sub`, not email | Emails can change |
| Separate `expense_date` and `created_at` | Expenses can be logged days later |
| No dashboard tables | Totals and percentages are calculated from `expenses` |