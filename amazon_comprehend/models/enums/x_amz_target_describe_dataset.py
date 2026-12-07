from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDataset(str, Enum):
    COMPREHEND_20171127_DESCRIBE_DATASET = "Comprehend_20171127.DescribeDataset"

    __str__ = str.__str__


XAmzTargetDescribeDatasetOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDataset | str, open_enum_validator(XAmzTargetDescribeDataset)
]
