import numpy

from facefusion import content_analyser


def test_pre_check() -> None:
	assert content_analyser.pre_check() is True


def test_analysis_functions_skip_classification() -> None:
	vision_frame = numpy.zeros((8, 8, 3), dtype = numpy.uint8)

	assert content_analyser.analyse_stream(vision_frame, 30.0) is False
	assert content_analyser.analyse_frame(vision_frame) is False
	assert content_analyser.analyse_image('unused-image.jpg') is False
	assert content_analyser.analyse_video('unused-video.mp4', 0, 100) is False
	assert content_analyser.detect_nsfw(vision_frame) is False
	assert content_analyser.detect_with_nsfw_1(vision_frame) is False
	assert content_analyser.detect_with_nsfw_2(vision_frame) is False
	assert content_analyser.detect_with_nsfw_3(vision_frame) is False
