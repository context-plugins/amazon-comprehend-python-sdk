from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_document_type_list_item import TypeDocumentTypeListItemOrStr


class DocumentTypeListItem(SdkBaseModel):
    page: Optional[int] = Field(default=UNSET, alias="Page")
    """Page number."""

    type_: Optional[TypeDocumentTypeListItemOrStr] = Field(default=UNSET, alias="Type")
    """Document type."""


class DocumentTypeListItemDict(TypedDict):
    page: NotRequired[int]
    type_: NotRequired[TypeDocumentTypeListItemOrStr]
