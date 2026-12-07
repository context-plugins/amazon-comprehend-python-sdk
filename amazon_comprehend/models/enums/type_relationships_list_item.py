from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRelationshipsListItem(str, Enum):
    """Only supported relationship is a child relationship."""

    CHILD = "CHILD"

    __str__ = str.__str__


TypeRelationshipsListItemOrStr: TypeAlias = Annotated[
    TypeRelationshipsListItem | str, open_enum_validator(TypeRelationshipsListItem)
]
