from fastapi import APIRouter
from services import test_service

#モジュール単位にルートを分割(後でmain.py側でapp.include_router(router) として統合)
router = APIRouter()

#一覧
@router.get("/test")  #テスト用
def test_endpoint():
    return "TEST"     #別ファイルの参照はせずに文言を直接返す

@router.get("/test_func")
def get_db():
    return test_service.get_db()

# @router.get("/rag_func")
#def　～～



# メモ
#ここではルートのみを記載し、DB処理や詳細ロジックは_serviceで実装。