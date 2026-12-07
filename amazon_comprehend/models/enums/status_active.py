from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusActive(str, Enum):
    """The status of the flywheel."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusActiveOrStr: TypeAlias = Annotated[StatusActive | str, open_enum_validator(StatusActive)]
