from fastapi import FastAPI, HTTPException, Request
from fastapi.exception_handlers import http_exception_handler
# from asgi_correlation_id.context import correlation_id
from fastapi.responses import JSONResponse
from app.api.api_v1.routes import api_router
from app.infra.config import settings
from app.shared.utils.error import DomainError
from app.container import Container

def include_router(main_app: FastAPI) -> None:
    main_app.include_router(api_router, prefix=settings.API_V1_STR)


# async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
#     return await http_exception_handler(
#         request,
#         HTTPException(
#             500,
#             "Internal server error",
#             headers={
#                 "X-Request-ID": correlation_id.get() or "",
#                 "Access-Control-Expose-Headers": "X-Request-ID",
#             },
#         ),
#     )

def domain_error_handler(request: Request, error: DomainError) -> JSONResponse:
    return JSONResponse(
        status_code=400,
        content={"message": error.message},
    )

def create_app() -> FastAPI:
    container = Container()
    container.wire(packages=["app.api"])

    main_app = FastAPI(
        title=settings.PROJECT_NAME, openapi_url=f"{settings.API_V1_STR}/openapi.json"
    )
    main_app.state.container = container
    # setup_cors(main_app)
    include_router(main_app)
    main_app.add_exception_handler(DomainError, domain_error_handler)
    main_app.add_exception_handler(Exception, unhandled_exception_handler)

    # @main_app.on_event("startup")
    # async def startup() -> None:
    #     await db.connect_db()

    # @main_app.on_event("shutdown")
    # async def shutdown() -> None:
    #     await db.disconnect_db()

    return main_app


app = create_app()