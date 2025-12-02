from app.repository.db.conversation import ConversationDBRepository
from app.domain.data.conversation import Conversation, CreateConversationProps, ConversationProps
from uuid import UUID

async def get_or_create_conversation_usecase(
    user_account_id: UUID, 
    conversation_repo: ConversationDBRepository
):
    conversation_props = await conversation_repo.get_by_user_id(user_account_id)
    if conversation_props is not None:
        conversation = Conversation(props=conversation_props)
        return conversation.props
    create_conversation_props = CreateConversationProps(user_account_id=user_account_id)
    conversation = Conversation.from_create_conversation_props(create_conversation_props)
    await conversation_repo.create(conversation.props)
    return conversation.props