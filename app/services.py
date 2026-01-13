import string
import random
from typing import Optional


class URLService:

    def __init__(self, repository):
        self.repository = repository

    def generate_short_id(self, length: int = 6) -> str:
        chars = string.ascii_letters + string.digits
        return ''.join(random.choice(chars) for _ in range(length))

    def shorten_url(self, original_url: str) -> str:
        existing_url = self.repository.find_by_original_url(original_url)
        if existing_url:
            return existing_url['short_id']

        short_id = self.generate_short_id()
        while self.repository.find_by_short_id(short_id):
            short_id = self.generate_short_id()

        self.repository.save_url(original_url, short_id)
        return short_id

    def get_original_url(self, short_id: str) -> Optional[str]:
        url_data = self.repository.find_by_short_id(short_id)
        return url_data['original_url'] if url_data else None
