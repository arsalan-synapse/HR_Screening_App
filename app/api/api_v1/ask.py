from dependency_injector.wiring import inject, Provide
from fastapi import APIRouter, Depends
from app.domain.usecase.ask_question import ask_question_usecase
from  app.container import Container
from app.repository.db.user_account import UserAccountDBRepository
from app.repository.db.conversation import ConversationDBRepository
from app.repository.db.discussion import DiscussionDBRepository
from app.domain.usecase.get_or_create_user_account import get_or_create_user_account_usecase
from app.domain.usecase.get_or_create_conversation import get_or_create_conversation_usecase
from app.domain.usecase.create_discussion import create_discussion_usecase
router = APIRouter()

@router.post("/")
@inject
async def ask_question(
    device_id: str, 
    question: str, 
    user_account_repo: UserAccountDBRepository = Depends(
        Provide[Container.user_account_db_repository]
    ),
    conversation_repo : ConversationDBRepository = Depends(
        Provide[Container.conversation_db_repository]
    ),
    discussion_repo : DiscussionDBRepository = Depends(
        Provide[Container.discussion_db_repository]
    )
    
    ) -> str:
    user_account_props = await get_or_create_user_account_usecase(device_id, user_account_repo)
    # print(user_account_props.id);exit()
    conversation_props = await get_or_create_conversation_usecase(user_account_props.id, conversation_repo)

    answer = ask_question_usecase(question)

    await create_discussion_usecase(question, answer, conversation_props.id, discussion_repo)
    return answer