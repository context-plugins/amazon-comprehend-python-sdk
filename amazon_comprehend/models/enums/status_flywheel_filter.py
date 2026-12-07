from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusFlywheelFilter(str, Enum):
    """Filter the flywheels based on the flywheel status."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusFlywheelFilterOrStr: TypeAlias = Annotated[StatusFlywheelFilter | str, open_enum_validator(StatusFlywheelFilter)]
