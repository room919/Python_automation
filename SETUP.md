---

# GitHub連携〜clone〜push手順（備忘）

---

## ① SSHキー作成

```bash
ssh-keygen -t ed25519 -f /c/temp/.ssh/id_ed25519
```

---

## ② SSHキーを読み込む

```bash
eval "$(ssh-agent -s)"
ssh-add /c/temp/.ssh/id_ed25519
```

---

## ③ 公開キーを取得

```bash
cat /c/temp/.ssh/id_ed25519.pub
```

表示される
`ssh-ed25519 AAAA...` をコピー

---

## ④ GitHubに登録

GitHub にログイン

1. Settings
2. SSH and GPG keys
3. New SSH key
4. 入力

   * Title：任意（例：Takko-PC）
   * Key：コピーした内容

---

## ⑤ 接続確認

```bash
ssh -i /c/temp/.ssh/id_ed25519 -T git@github.com
```

初回のみ

```
yes
```

成功メッセージ

```
Hi ユーザー名! You've successfully authenticated
```

---

# ⑥ クローン（他人のリポジトリを取得）

```bash
git clone git@github.com:Gritwise/git-sandbox.git
```

```bash
cd git-sandbox
```

---

## ⑦ 状態確認

```bash
git remote -v
```

表示例

```
origin  git@github.com:Gritwise/git-sandbox.git (fetch)
origin  git@github.com:Gritwise/git-sandbox.git (push)
```

※ この状態ではpush不可

---

# ⑧ 自分のリポジトリを作成

GitHub で

1. New repository
2. Repository name：git-sandbox
3. 作成

---

# ⑨ 接続先を自分のリポジトリに変更

```bash
git remote set-url origin git@github.com:room919/git-sandbox.git
```

---

## ⑩ 接続先確認

```bash
git remote -v
```

```
origin  git@github.com:room919/git-sandbox.git (fetch)
origin  git@github.com:room919/git-sandbox.git (push)
```

---

# ⑪ 変更を反映（push）

```bash
git add .
git commit -m "initial commit"
git push -u origin main
```

---

# 補足

* cloneは「取得」
* pushは「自分のリポジトリのみ可能」
* 他人のリポジトリには直接pushできな

---

# GitHub連携〜clone〜push手順（備忘）

---

## ① SSHキー作成

```bash
ssh-keygen -t ed25519 -f /c/temp/.ssh/id_ed25519
```

---

## ② SSHキーを読み込む

```bash
eval "$(ssh-agent -s)"
ssh-add /c/temp/.ssh/id_ed25519
```

---

## ③ 公開キーを取得

```bash
cat /c/temp/.ssh/id_ed25519.pub
```

表示される
`ssh-ed25519 AAAA...` をコピー

---

## ④ GitHubに登録

GitHub にログイン

1. Settings
2. SSH and GPG keys
3. New SSH key
4. 入力

   * Title：任意（例：Takko-PC）
   * Key：コピーした内容

---

## ⑤ 接続確認

```bash
ssh -i /c/temp/.ssh/id_ed25519 -T git@github.com
```

初回のみ

```
yes
```

成功メッセージ

```
Hi ユーザー名! You've successfully authenticated
```

---

# ⑥ クローン（他人のリポジトリを取得）

```bash
git clone git@github.com:Gritwise/git-sandbox.git
```

```bash
cd git-sandbox
```

---

## ⑦ 状態確認

```bash
git remote -v
```

表示例

```
origin  git@github.com:Gritwise/git-sandbox.git (fetch)
origin  git@github.com:Gritwise/git-sandbox.git (push)
```

※ この状態ではpush不可

---

# ⑧ 自分のリポジトリを作成

GitHub で

1. New repository
2. Repository name：git-sandbox
3. 作成

---

# ⑨ 接続先を自分のリポジトリに変更

```bash
git remote set-url origin git@github.com:room919/git-sandbox.git
```

---

## ⑩ 接続先確認

```bash
git remote -v
```

```
origin  git@github.com:room919/git-sandbox.git (fetch)
origin  git@github.com:room919/git-sandbox.git (push)
```

---

# ⑪ 変更を反映（push）

```bash
git add .
git commit -m "initial commit"
git push -u origin main
```

---

# 補足

* cloneは「取得」
* pushは「自分のリポジトリのみ可能」
* 他人のリポジトリには直接pushできない
---

# GitHub連携〜clone〜push手順（備忘）

---

## ① SSHキー作成

```bash
ssh-keygen -t ed25519 -f /c/temp/.ssh/id_ed25519
```

---

## ② SSHキーを読み込む

```bash
eval "$(ssh-agent -s)"
ssh-add /c/temp/.ssh/id_ed25519
```

---

## ③ 公開キーを取得

```bash
cat /c/temp/.ssh/id_ed25519.pub
```

表示される
`ssh-ed25519 AAAA...` をコピー

---

## ④ GitHubに登録

GitHub にログイン

1. Settings
2. SSH and GPG keys
3. New SSH key
4. 入力

   * Title：任意（例：Takko-PC）
   * Key：コピーした内容

---

## ⑤ 接続確認

```bash
ssh -i /c/temp/.ssh/id_ed25519 -T git@github.com
```

初回のみ

```
yes
```

成功メッセージ

```
Hi ユーザー名! You've successfully authenticated
```

---

# ⑥ クローン（他人のリポジトリを取得）

```bash
git clone git@github.com:Gritwise/git-sandbox.git
```

```bash
cd git-sandbox
```

---

## ⑦ 状態確認

```bash
git remote -v
```

表示例

```
origin  git@github.com:Gritwise/git-sandbox.git (fetch)
origin  git@github.com:Gritwise/git-sandbox.git (push)
```

※ この状態ではpush不可

---

# ⑧ 自分のリポジトリを作成

GitHub で

1. New repository
2. Repository name：git-sandbox
3. 作成

---

# ⑨ 接続先を自分のリポジトリに変更

```bash
git remote set-url origin git@github.com:room919/git-sandbox.git
```

---

## ⑩ 接続先確認

```bash
git remote -v
```

```
origin  git@github.com:room919/git-sandbox.git (fetch)
origin  git@github.com:room919/git-sandbox.git (push)
```

---

# ⑪ 変更を反映（push）

```bash
git add .
git commit -m "initial commit"
git push -u origin main
```

---

# 補足

* cloneは「取得」
* pushは「自分のリポジトリのみ可能」
* 他人のリポジトリには直接pushできない

