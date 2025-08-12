# ベースイメージに公式の python を使用
FROM python:3.11-slim

# 作業ディレクトリの作成
WORKDIR /app

# ソースコードと依存関係ファイルをコピー
COPY requirements.txt .
COPY . .

# 依存パッケージのインストール
RUN pip install --no-cache-dir -r requirements.txt

# uvicornでFastAPIアプリを起動

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]