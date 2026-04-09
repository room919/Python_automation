# データベース設計書 (Sample)

現在はJSONファイルで運用していますが、将来のリレーショナルデータベースへの移行を想定した設計案です。

## 1. ER図 (Mermaid)

```mermaid
erDiagram
    TASKS {
        int id PK
        string title
        string description
        string status
        datetime created_at
        datetime updated_at
    }
```

## 2. テーブル定義 (TASKS)

| 物理名 | 論理名 | 型 | 制約 | 備考 |
| :--- | :--- | :--- | :--- | :--- |
| id | ID | INTEGER | PK, AUTO_INCREMENT | |
| title | タイトル | VARCHAR(255) | NOT NULL | |
| description | 詳細 | TEXT | | |
| status | 状態 | VARCHAR(20) | NOT NULL | todo, done, in-progress |
| created_at | 作成日時 | DATETIME | DEFAULT CURRENT_TIMESTAMP | |
| updated_at | 更新日時 | DATETIME | | |
