from pathlib import Path

from streamlit.testing.v1 import AppTest


def test_demo_search_and_clear():
    app = AppTest.from_file(Path(__file__).parents[1] / "app.py", default_timeout=20).run()
    assert not app.exception
    next(b for b in app.button if b.label == "Load demo documents").click().run()
    assert not app.exception
    assert app.metric[0].value == "3"
    app.text_input[0].set_value("multifactor authentication")
    next(b for b in app.button if b.label == "Search").click().run()
    assert not app.exception
    assert any("IT security guide.pdf" in text.value for text in app.text)
    next(b for b in app.button if b.label == "Clear knowledge base").click().run()
    assert app.metric[0].value == "0"
