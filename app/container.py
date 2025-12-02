from dependency_injector import containers, providers
from app.shared.infra.database import get_db
from app.repository.db.user_account import UserAccountDBRepository
from app.repository.db.conversation import ConversationDBRepository
from app.repository.db.discussion import DiscussionDBRepository


class Container(containers.DeclarativeContainer):
    db_pool = providers.Resource(get_db)

    user_account_db_repository = providers.Factory(
        UserAccountDBRepository, db_session=db_pool
    )
    conversation_db_repository = providers.Factory(
        ConversationDBRepository, db_session=db_pool
    )
    discussion_db_repository = providers.Factory(
        DiscussionDBRepository, db_session=db_pool
    )