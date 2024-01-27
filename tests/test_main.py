import pytest
from ollama_local_ai.main import OllamaLocalAi


class TestOllamaLocalAi:
    def setup_method(self):
        self.app = OllamaLocalAi()

    def test_init(self):
        assert self.app.data == {}

    def test_run(self):
        result = self.app.run({'key': 'VALUE'})
        assert 'key' in result

    def test_process(self):
        result = self.app.process({'name': ' Test '})
        assert result['name'] == 'test'

    def test_transform_string(self):
        assert self.app._transform(' Hello ') == 'hello'

    def test_transform_number(self):
        assert self.app._transform(42) == 42