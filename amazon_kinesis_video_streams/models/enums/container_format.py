from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContainerFormat(str, Enum):
    """Specifies which format should be used for packaging the media. Specifying the FRAGMENTED_MP4 container format
    packages the media into MP4 fragments (fMP4 or CMAF). This is the recommended packaging because there is minimal
    packaging overhead. The other container format option is MPEG_TS. HLS has supported MPEG TS chunks since it was
    released and is sometimes the only supported packaging on older HLS players. MPEG TS typically has a 5-25 percent
    packaging overhead. This means MPEG TS typically requires 5-25 percent more bandwidth and cost than fMP4. The
    default is FRAGMENTED_MP4."""

    FRAGMENTED_MP4 = "FRAGMENTED_MP4"
    MPEG_TS = "MPEG_TS"

    __str__ = str.__str__


ContainerFormatOrStr: TypeAlias = Annotated[ContainerFormat | str, open_enum_validator(ContainerFormat)]
