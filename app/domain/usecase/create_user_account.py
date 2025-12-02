from app.repository.db.user_account import UserAccountDBRepository
from app.domain.data.user_account import CreateUserAccountProps, UserAccountProps, UserAccount
from app.shared.utils.error import DomainError

async def create_user_account_usecase(device_id: str, user_account_repo: UserAccountDBRepository) -> UserAccountProps:
    user_account_props = await user_account_repo.get_by_device_id(device_id)
    if user_account_props is not None:
        user_account = UserAccount(props=user_account_props)
        return user_account.props
    create_user_account_props = CreateUserAccountProps(device_id=device_id)
    user_account = UserAccount.from_create_user_account_props(create_user_account_props)
    await user_account_repo.create(user_account.props)
    return user_account.props