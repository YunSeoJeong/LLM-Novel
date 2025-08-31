import os
import sys
import pytest
import configparser
from unittest.mock import patch, MagicMock

# Add the parent directory to the path to import novel_writer
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from novel_writer.services.llm_service import LLMService


def test_llm_service_initialization():
    """LLMService가 유효한 API 키로 정상적으로 초기화되는지 테스트합니다."""
    # config.ini에서 API 키를 읽어옵니다.
    config = configparser.ConfigParser()
    config.read('novel_writer/config.ini')
    api_key = config.get('LLM', 'api_key')
    
    service = LLMService(api_key)
    assert service is not None


@pytest.mark.api_call
def test_request_generation_with_valid_prompt():
    """request_generation 메서드가 유효한 프롬프트에 대해 문자열을 반환하는지 테스트합니다."""
    # config.ini에서 API 키를 읽어옵니다.
    config = configparser.ConfigParser()
    config.read('novel_writer/config.ini')
    api_key = config.get('LLM', 'api_key')
    
    service = LLMService(api_key)
    prompt = "고양이에 대한 100자 이내의 시를 작성해줘"
    result = service.request_generation(prompt)
    print(f"Generated text: {result}")  # 결과 출력
    assert isinstance(result, str)
    assert len(result) > 0


def test_request_generation_with_invalid_api_key():
    """request_generation 메서드가 유효하지 않은 API 키로 예외를 발생시키는지 테스트합니다."""
    api_key = "invalid_api_key"
    
    # genai.Client 생성 시 예외를 발생하도록 Mock 설정
    with patch('novel_writer.services.llm_service.genai.Client', side_effect=Exception("Invalid API key")):
        with pytest.raises(Exception) as exc_info:
            service = LLMService(api_key)
        assert "Invalid API key" in str(exc_info.value)