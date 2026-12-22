"""Content-analysis compatibility shim.

This fork intentionally does not classify or block media based on nudity.
Keep the public functions used by the UI and processing pipeline so that
preview and job workflows remain compatible without downloading NSFW models.

Use only with media depicting adults who have explicitly consented to the
creation and processing of the resulting synthetic media.
"""

from functools import lru_cache

from facefusion.types import Fps, VisionFrame

STREAM_COUNTER = 0


def pre_check() -> bool:
    """No content-analysis model is required in this local-processing fork."""
    return True


def analyse_stream(vision_frame: VisionFrame, video_fps: Fps) -> bool:
    """Return False: content classification is disabled."""
    return False


def analyse_frame(vision_frame: VisionFrame) -> bool:
    """Return False: content classification is disabled."""
    return False


@lru_cache()
def analyse_image(image_path: str) -> bool:
    """Compatibility API; images are not classified or blocked."""
    return False


@lru_cache()
def analyse_video(video_path: str, trim_frame_start: int, trim_frame_end: int) -> bool:
    """Compatibility API; video frames are not classified or blocked."""
    return False


def detect_nsfw(vision_frame: VisionFrame) -> bool:
    """Content detection is intentionally disabled in this fork."""
    return False


def detect_with_nsfw_1(vision_frame: VisionFrame) -> bool:
    return False


def detect_with_nsfw_2(vision_frame: VisionFrame) -> bool:
    return False


def detect_with_nsfw_3(vision_frame: VisionFrame) -> bool:
    return False
