from db import get_connection
from fastapi import HTTPException
from psycopg2 import DatabaseError

#DB処理や詳細ロジックを実装。
def get_db():
    conn = get_connection()
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM TEST_DB")           #参照するDB
                rows = cur.fetchall()
                columns = [desc[0] for desc in cur.description]
                chats = [dict(zip(columns, row)) for row in rows]
        return chats
    except DatabaseError as e:
        raise HTTPException(status_code=500, detail=f"取得に失敗しました: {str(e)}")
    finally:
        conn.close()

# def ～




#個別にAzureの設定を行う場合に下記が必要かも？ただ、chatGPTによるとmain側でいいとのことだった。
#実装時には、途切れた場合にどうするかの処理も含め要検討。一旦メモとして記載
# @app.on_event("startup")
# async def startup_azure():
#     endpoint = os.environ.get("AZURE_OPENAI_ENDPOINT")  # ここ環境変数名を合わせて！
#     project_resource_id = os.environ.get("AZURE_AI_PROJECT_RESOURCE_ID")  
#     credential = DefaultAzureCredential(exclude_shared_token_cache_credential=True)
#     ai_project = AIProjectClient(
#         credential=credential,
#         endpoint=endpoint,
#         api_version="2025-05-15-preview"
#     )
#     app.state.ai_project = ai_project
#     app.state.project_resource_id = project_resource_id