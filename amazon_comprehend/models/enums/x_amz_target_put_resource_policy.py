from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutResourcePolicy(str, Enum):
    COMPREHEND_20171127_PUT_RESOURCE_POLICY = "Comprehend_20171127.PutResourcePolicy"

    __str__ = str.__str__


XAmzTargetPutResourcePolicyOrStr: TypeAlias = Annotated[
    XAmzTargetPutResourcePolicy | str, open_enum_validator(XAmzTargetPutResourcePolicy)
]
