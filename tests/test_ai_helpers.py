import pytest

from ai_helpers import build_final_result, evaluate_answer, generate_questions
from avatar import avatar_status, create_managed_agent, get_agent_transcript
from utils import clean_one_line, validate_pdf


class FakeUpload:
    name = "resume.pdf"
    size = 1024


def test_clean_one_line_collapses_whitespace():
    assert clean_one_line("  Python   \n Developer  ") == "Python Developer"


def test_validate_pdf_accepts_pdf_within_limit():
    valid, message = validate_pdf(FakeUpload(), 5)
    assert valid
    assert message == "PDF file is valid."


def test_validate_pdf_rejects_non_pdf():
    class File:
        name = "resume.txt"
        size = 1024

    valid, message = validate_pdf(File(), 5)
    assert not valid
    assert "PDF" in message


def test_groq_404_includes_provider_error_and_configuration_hint(monkeypatch):
    class FakeResponse:
        status_code = 404
        ok = False

        @staticmethod
        def json():
            return {"error": {"message": "The model was not found or is unavailable."}}

    monkeypatch.setattr("ai_helpers._secret", lambda name, default="": {
        "GROQ_API_KEY": "test-key",
        "GROQ_MODEL": "openai/gpt-oss-120b",
        "GROQ_API_URL": "https://api.groq.com/openai/v1/chat/completions",
        "GROQ_TIMEOUT_SECONDS": "30",
    }.get(name, default))
    monkeypatch.setattr("ai_helpers.requests.post", lambda *_args, **_kwargs: FakeResponse())

    with pytest.raises(RuntimeError, match="model was not found.*GROQ_MODEL"):
        from ai_helpers import _groq_request

        _groq_request("system", "user")


def test_generate_questions_are_unique_and_balanced(monkeypatch):
    categories = ["resume_projects", "technical", "problem_solving", "communication"] * 2
    monkeypatch.setattr(
        "ai_helpers._groq_request",
        lambda *_: {
            "questions": [
                {"question": f"Question {index + 1}", "category": category}
                for index, category in enumerate(categories)
            ]
        },
    )
    questions = generate_questions("Python Developer", {"skills": ["Python", "FastAPI"]}, 8)
    assert len(questions) == 8
    assert len({item["question"] for item in questions}) == 8
    assert len({item["category"] for item in questions}) >= 4


def test_generate_questions_requires_valid_groq_output(monkeypatch):
    monkeypatch.setattr("ai_helpers._groq_request", lambda *_: {"questions": []})
    try:
        generate_questions("Python Developer", {}, 8)
    except ValueError as exc:
        assert "fewer questions" in str(exc)
    else:
        raise AssertionError("Invalid Groq output should not silently fall back.")


def test_evaluate_answer_returns_valid_score(monkeypatch):
    monkeypatch.setattr(
        "ai_helpers._groq_request",
        lambda *_: {
            "score": 8,
            "feedback": "Correct and clear.",
            "strengths": ["Explained the concept"],
            "improvements": ["Add an example"],
        },
    )
    result = evaluate_answer("Explain Python decorators.", "They are functions that wrap another function.", "Python Developer", "technical")
    assert 0 <= result["score"] <= 10
    assert result["max_score"] == 10
    assert isinstance(result["feedback"], str)


def test_evaluate_answer_normalizes_fraction_score(monkeypatch):
    monkeypatch.setattr(
        "ai_helpers._groq_request",
        lambda *_: {
            "score": "8/10",
            "max_score": 10,
            "feedback": "Correct and clear.",
            "strengths": ["Explained the concept"],
            "improvements": [],
        },
    )
    result = evaluate_answer("Question", "Answer", "Role", "technical")
    assert result["score"] == 8
    assert result["max_score"] == 10


def test_evaluate_answer_retries_invalid_score_once(monkeypatch):
    responses = iter([
        {
            "score": "strong",
            "feedback": "Good answer.",
            "strengths": [],
            "improvements": [],
        },
        {
            "score": 7,
            "max_score": 10,
            "feedback": "Relevant and clear.",
            "strengths": ["Relevant explanation"],
            "improvements": ["Add an example"],
        },
    ])
    calls = []

    def fake_request(system_prompt, user_prompt):
        calls.append((system_prompt, user_prompt))
        return next(responses)

    monkeypatch.setattr("ai_helpers._groq_request", fake_request)
    result = evaluate_answer("Question", "Answer", "Role", "technical")
    assert result["score"] == 7
    assert len(calls) == 2
    assert "numeric JSON value" in calls[1][0]


def test_answer_evaluation_requires_groq(monkeypatch):
    monkeypatch.setattr("ai_helpers._secret", lambda *_: "")
    try:
        evaluate_answer("Question", "Answer", "Role", "technical")
    except RuntimeError as exc:
        assert "API key is not configured" in str(exc)
    else:
        raise AssertionError("Answer evaluation must not use a local demo score.")


def test_final_weights_and_category_scores():
    answers = [
        {"category": "technical", "question": "q", "answer_text": "a",
         "evaluation": {"score": 8, "feedback": "Good", "strengths": [], "improvements": []}},
        {"category": "problem_solving", "question": "q", "answer_text": "a",
         "evaluation": {"score": 6, "feedback": "Okay", "strengths": [], "improvements": []}},
    ]
    result = build_final_result(answers)
    assert 0 <= result["overall"] <= 100
    assert result["category_scores"]["Technical / role knowledge"] == 80
    assert result["category_scores"]["Communication and answer structure"] is None


def test_avatar_status_requires_credentials(monkeypatch):
    monkeypatch.setattr("avatar._secret", lambda *_: "")
    available, message = avatar_status()
    assert not available
    assert "BEY_API_KEY" in message


def test_create_managed_agent_uses_groq_and_avatar(monkeypatch):
    class FakeResponse:
        ok = True

        @staticmethod
        def json():
            return {"id": "agent-123"}

    monkeypatch.setattr("avatar._secret", lambda name, default="": {
        "BEY_API_KEY": "test-bey-key",
        "BEY_AVATAR_ID": "avatar-123",
        "GROQ_API_KEY": "test-groq-key",
        "GROQ_MODEL": "test-model",
        "BEYOND_PRESENCE_API_URL": "https://api.bey.dev",
    }.get(name, default))
    monkeypatch.setattr("avatar._groq_external_api_id", lambda: "external-api-123")
    captured = {}

    def fake_post(url, **kwargs):
        captured["url"] = url
        captured["payload"] = kwargs["json"]
        return FakeResponse()

    monkeypatch.setattr("avatar.requests.post", fake_post)
    agent = create_managed_agent(
        "Alex",
        "Python Developer",
        {"skills": ["Python"]},
        [{"question_id": 1, "question": "Describe a project.", "category": "resume_projects"}],
    )
    assert agent["agent_url"] == "https://bey.chat/agent-123"
    assert captured["url"].endswith("/v1/agents")
    assert captured["payload"]["avatar_id"] == "avatar-123"
    assert captured["payload"]["llm"]["api_id"] == "external-api-123"
    assert "Describe a project." in captured["payload"]["system_prompt"]


def test_get_agent_transcript_uses_managed_agent_conversation(monkeypatch):
    class FakeResponse:
        ok = True

        def __init__(self, data):
            self.data = data

        def json(self):
            return self.data

    monkeypatch.setattr("avatar._secret", lambda name, default="": {
        "BEY_API_KEY": "test-bey-key",
        "BEYOND_PRESENCE_API_URL": "https://api.bey.dev",
    }.get(name, default))
    calls = []

    def fake_get(url, **kwargs):
        calls.append(url)
        if url.endswith("/v1/conversations"):
            return FakeResponse({"data": [{"id": "conversation-123", "agent_id": "agent-123"}]})
        return FakeResponse([
            {"sender": "ai", "message": "First question"},
            {"sender": "user", "message": "Candidate answer"},
        ])

    monkeypatch.setattr("avatar.requests.get", fake_get)
    transcript = get_agent_transcript("agent-123")
    assert transcript == [
        {"sender": "ai", "message": "First question"},
        {"sender": "user", "message": "Candidate answer"},
    ]
    assert calls[-1].endswith("/v1/conversations/conversation-123/messages")