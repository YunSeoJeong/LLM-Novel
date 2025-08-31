import configparser
from google import genai


class LLMService:
    """
    Google Gemini API를 사용하여 텍스트 생성 서비스를 제공하는 클래스.
    
    Attributes:
        model: Google Generative AI 모델 인스턴스.
    """
    
    def __init__(self, api_key: str) -> None:
        """
        LLMService 인스턴스를 초기화합니다.
        
        Args:
            api_key (str): Google Gemini API 키.
        """
        self.client = genai.Client(api_key=api_key)
        
        # config.ini에서 모델 이름을 읽어옵니다.
        config = configparser.ConfigParser()
        config.read('novel_writer/config.ini')
        self.model_name = config.get('LLM', 'model')
        
    def request_generation(self, prompt: str) -> str:
        """
        주어진 프롬프트를 사용하여 텍스트를 생성합니다.
        
        Args:
            prompt (str): 텍스트 생성을 위한 프롬프트.
            
        Returns:
            str: 생성된 텍스트.
            
        Raises:
            Exception: API 요청 중 발생한 예외.
        """
        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt
            )
            return response.text
        except Exception as e:
            # API 요청 중 발생한 예외를 다시 발생시켜 상위 레벨에서 처리할 수 있도록 합니다.
            raise e