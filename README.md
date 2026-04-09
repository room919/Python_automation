# Git/GitHub サンドボックス (Git Sandbox)

IT未経験者、エンジニア初心者向けのGit/GitHub研修用サンドボックスリポジトリです。
このリポジトリ内では、何をしても（壊しても）自由です。

## 1. ディレクトリ構成

```text
git-sandbox
    ├── src
    │   ├── main        # アプリケーションのコード
    │   └── test        # テストコード
    ├── docs            # 設計書・ドキュメント類
    │   ├── screen      # 画面定義書
    │   ├── report      # 帳票定義書
    │   ├── architecture # システム構成・アーキテクチャ
    │   ├── rule        # プロジェクト内ルール
    │   ├── database    # データベース設計
    │   └── api         # API仕様書
    ├── .gitignore      # Git管理除外ファイルの設定
    └── README.md       # このファイル
```

## 2. 練習用システム (Python)

簡単なタスク管理システムが `src/main/task_manager.py` に用意されています。

### 実行方法

以下のコマンドで、タスクの追加と一覧表示を試せます。

```bash
python src/main/task_manager.py
```

※ 実行すると、同じディレクトリに `tasks.json` が生成されますが、Git管理からは自動的に除外されます。

## 3. Gitの練習ステップ（例）

1. **Clone**: 自分のPCにリポジトリをコピーする。
2. **Branch**: `feature/add-my-doc` ブランチを作成する。
3. **Modify**: `docs/rule/coding_guidelines.md` に自分なりのルールを追加してみる。
4. **Commit / Push**: 変更を保存してGitHubへ送信する。
5. **Pull Request**: GitHub上でPRを作成し、レビューを受ける。

## 4. 注意事項

- 研修用のため、機密情報（パスワード等）は絶対にコミットしないでください。
- 衝突（コンフリクト）が発生した場合は、周囲やメンターに相談しながら解決してみてください。
