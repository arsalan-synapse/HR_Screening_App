from app.repository.db.discussion import DiscussionDBRepository
from uuid import UUID
from app.domain.data.discussion import Discussion, DiscussionProps, CreateDiscussionProps

async def create_discussion_usecase(
    question: str, 
    answer: str, 
    conversation_id : UUID, 
    discussion_repo: DiscussionDBRepository
):
    create_discussion_props = CreateDiscussionProps(question=question, answer=answer, conversation_id=conversation_id)
    discussion = Discussion.from_create_discussion_props(create_discussion_props)
    await discussion_repo.create(discussion.props)