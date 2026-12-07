from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mode_document_classification_config import ModeDocumentClassificationConfigOrStr


class DocumentClassificationConfig(SdkBaseModel):
    mode: ModeDocumentClassificationConfigOrStr = Field(alias="Mode")
    """Classification mode indicates whether the documents are MULTI_CLASS or MULTI_LABEL."""

    labels: Optional[list[str]] = Field(default=UNSET, alias="Labels")
    """One or more labels to associate with the custom classifier."""


class DocumentClassificationConfigDict(TypedDict):
    mode: ModeDocumentClassificationConfigOrStr
    labels: NotRequired[list[str]]
