from fastapi import HTTPException

def raise_http_error(status_code: int, message: str, error: Exception = None):
    detail = {"message": message}
    if error:
        detail["error"] = str(error)
    raise HTTPException(status_code=status_code, detail=detail)