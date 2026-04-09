# アーキテクチャ設計書 (Sample)

## 1. システム構成
本システムは、シンプルなスタンドアロンアプリケーションです。

### 全体アーキテクチャ
```mermaid
graph TD
    User([ユーザー])
    CLI[CLI入力]
    Main[TaskManager Core]
    File[(JSONファイル)]

    User --> CLI
    CLI --> Main
    Main --> File
```

## 2. モジュール構成
- `src/main/task_manager.py`: 中心となるビジネスロジック。
- `src/test/test_task_manager.py`: 単体テストコード。
- `tasks.json`: 永続化データ（JSON形式）。

## 3. データの流れ
1. ユーザーがコマンドを実行する。
2. `TaskManager` クラスがインスタンス化される。
3. `_load_tasks` により `tasks.json` からデータが読み込まれる。
4. 処理（追加・削除・更新）が行われ、`_save_tasks` によりファイルが更新される。
