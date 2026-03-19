from .full_name_updated import FullNameUpdated
from .user_created import UserCreated
from .user_deleted import UserDeleted
from .username_updated import UsernameUpdated
#comments: Очень непонятно, почему события, связанные с пользователем находятся здесь, а не в директории /application/user/events
# Я бы перенес их именно туда
__all__ = (
    "UserCreated",
    "UserDeleted",
    "UsernameUpdated",
    "FullNameUpdated",
)
