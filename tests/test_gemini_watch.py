import json

import pytest

import gemini_watch as gw

URL = "https://www.youtube.com/watch?v=lCD7leAyMYo"


def test_build_request_window_and_fps():
    body = gw.build_request(URL, "list cuts", start=0, end=120.5, fps=4, resolution="low", temperature=0)
    video, text = body["contents"][0]["parts"]
    assert video["fileData"]["fileUri"] == URL
    assert video["videoMetadata"] == {"startOffset": "0s", "endOffset": "120.5s", "fps": 4}
    assert text == {"text": "list cuts"}
    assert body["generationConfig"] == {"mediaResolution": "MEDIA_RESOLUTION_LOW", "temperature": 0}


def test_build_request_minimal_has_no_metadata():
    body = gw.build_request(URL, "q")
    assert "videoMetadata" not in body["contents"][0]["parts"][0]
    assert "generationConfig" not in body


@pytest.mark.parametrize(
    "kwargs",
    [{"url": "https://vimeo.com/1"}, {"start": 10, "end": 5}, {"fps": 0}, {"fps": 30}],
)
def test_build_request_rejects_bad_input(kwargs):
    args = {"url": URL, "prompt": "q", **kwargs}
    with pytest.raises(gw.GeminiError):
        gw.build_request(**args)


def test_generate_and_answer_text_skip_thoughts():
    seen = {}

    def transport(url, headers, body):
        seen.update(url=url, headers=headers, body=json.loads(body))
        resp = {"candidates": [{"content": {"parts": [{"text": "plan", "thought": True}, {"text": "00:01.5 cut"}]}}]}
        return 200, json.dumps(resp).encode()

    resp = gw.generate(gw.build_request(URL, "q"), "gemini-x", "KEY", transport)
    assert seen["url"].endswith("/models/gemini-x:generateContent")
    assert seen["headers"]["x-goog-api-key"] == "KEY"
    assert gw.answer_text(resp) == "00:01.5 cut"


def test_generate_raises_on_http_error():
    def transport(url, headers, body):
        return 400, json.dumps({"error": {"message": "bad video"}}).encode()

    with pytest.raises(gw.GeminiError, match="bad video"):
        gw.generate(gw.build_request(URL, "q"), "m", "K", transport)


def test_main_requires_key(monkeypatch, capsys):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    assert gw.main([URL, "--prompt", "q"]) == 2
    assert "GEMINI_API_KEY" in capsys.readouterr().err
