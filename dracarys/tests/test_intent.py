from unittest.mock import MagicMock
from dracarys.brain.intent import IntentClassifier, Intent

classifier = IntentClassifier(engine=MagicMock())


def test_post_signals():
    result = classifier.classify_simple("post this photo")
    assert result == Intent.POST

def test_schedule_signals():
    result = classifier.classify_simple("schedule this for tomorrow")
    assert result == Intent.SCHEDULE

def test_question_signals():
    result = classifier.classify_simple("what's my engagement?")
    assert result == Intent.QUESTION

def test_auto_signals():
    result = classifier.classify_simple("handle everything")
    assert result == Intent.AUTO

def test_image_generate_signals():
    result = classifier.classify_simple("generate an image of...")
    assert result == Intent.IMAGE_GENERATE

def test_chat_fallback():
    result = classifier.classify_simple("hello")
    assert result == Intent.CHAT

def test_long_messages():
    result = classifier.classify_simple("Hey, I just captured an amazing sunset photo and I would love to share it with everyone on my profile today.")
    assert result == Intent.POST