from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.job_status_stop_key_phrases_detection_job_response import JobStatusStopKeyPhrasesDetectionJobResponseOrStr


class StopKeyPhrasesDetectionJobResponse(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="JobId")
    """The identifier of the key phrases detection job to stop."""

    job_status: Optional[JobStatusStopKeyPhrasesDetectionJobResponseOrStr] = Field(default=UNSET, alias="JobStatus")
    """Either STOP_REQUESTED if the job is currently running, or STOPPED if the job was previously stopped with the
    StopKeyPhrasesDetectionJob operation."""


class StopKeyPhrasesDetectionJobResponseDict(TypedDict):
    job_id: NotRequired[str]
    job_status: NotRequired[JobStatusStopKeyPhrasesDetectionJobResponseOrStr]
