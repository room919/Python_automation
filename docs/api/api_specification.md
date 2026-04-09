# API仕様書 (Sample)

将来のSPA (Single Page Application) 化やモバイルアプリ連携を想定した、仮想的なAPI仕様です。

## 1. タスク一覧取得
- **URL**: `GET /api/v1/tasks`
- **レスポンス**:
    ```json
    [
        {
            "id": 1,
            "title": "サンプルタスク",
            "status": "todo"
        }
    ]
    ```

## 2. タスク登録
- **URL**: `POST /api/v1/tasks`
- **リクエスト**:
    ```json
    {
        "title": "新規タスク",
        "description": "内容詳細"
    }
    ```
- **レスポンス**: `201 Created`

## 3. タスク完了
- **URL**: `PATCH /api/v1/tasks/{id}/complete`
- **レスポンス**: `200 OK`
