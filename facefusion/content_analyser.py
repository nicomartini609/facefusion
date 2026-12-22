"""Content-analysis compatibility shim for local, consent-based media workflows.

This fork does not classify media for nudity. The public functions remain
available so existing preview and video-processing call sites stay compatible.
"""

from functools import lru_cache

from facefusion.types import Fps, VisionFrame

STREAM_COUNTER = 0


def pre_check() -> bool:
	"""No content-analysis models are required."""
	return True


def analyse_stream(vision_frame : VisionFrame, video_fps : Fps) -> bool:
	"""Skip stream classification."""
	return False


def analyse_frame(vision_frame : VisionFrame) -> bool:
	"""Skip frame classification."""
	return False


@lru_cache()
def analyse_image(image_path : str) -> bool:
	"""Skip image classification without reading or downloading models."""
	return False


@lru_cache()
def analyse_video(video_path : str, trim_frame_start : int, trim_frame_end : int) -> bool:
	"""Skip video classification without scanning frames or downloading models."""
	return False


def detect_nsfw(vision_frame : VisionFrame) -> bool:
	"""Compatibility function; classification is disabled."""
	return False


def detect_with_nsfw_1(vision_frame : VisionFrame) -> bool:
	return False


def detect_with_nsfw_2(vision_frame : VisionFrame) -> bool:
	return False


def detect_with_nsfw_3(vision_frame : VisionFrame) -> bool:
	return False
