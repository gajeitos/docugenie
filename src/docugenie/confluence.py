import requests


class ConfluenceTool:
    """Tool to create/update Confluence pages"""

    def __init__(self, base_url: str, email: str, api_token: str, space_key: str):
        self.base_url = base_url.rstrip("/")
        self.auth = (email, api_token)
        self.space_key = space_key
        self.headers = {"Content-Type": "application/json"}

    def create_or_update_page(self, title: str, content: str, parent_id: str = None) -> dict:
        """Create new page or update if exists"""

        # Check if page exists
        existing_page = self._find_page(title)

        if existing_page:
            return self._update_page(existing_page["id"], title, content, existing_page["version"]["number"])
        else:
            return self._create_page(title, content, parent_id)

    def _find_page(self, title: str) -> dict:
        """Find page by title"""
        url = f"{self.base_url}/rest/api/content"
        params = {"title": title, "spaceKey": self.space_key, "expand": "version"}

        response = requests.get(url, auth=self.auth, params=params)
        if response.status_code == 200:
            results = response.json().get("results", [])
            return results[0] if results else None
        return None

    def _create_page(self, title: str, content: str, parent_id: str = None) -> dict:
        """Create new Confluence page"""
        url = f"{self.base_url}/rest/api/content"

        data = {
            "type": "page",
            "title": title,
            "space": {"key": self.space_key},
            "body": {"storage": {"value": self._markdown_to_confluence(content), "representation": "storage"}},
        }

        if parent_id:
            data["ancestors"] = [{"id": parent_id}]

        response = requests.post(url, auth=self.auth, headers=self.headers, json=data)

        if response.status_code == 200:
            print(f"✅ Created page: {title}")
            return response.json()
        else:
            print(f"❌ Failed to create page: {response.status_code} - {response.text}")
            return {}

    def _update_page(self, page_id: str, title: str, content: str, current_version: int) -> dict:
        """Update existing Confluence page"""
        url = f"{self.base_url}/rest/api/content/{page_id}"

        data = {
            "id": page_id,
            "type": "page",
            "title": title,
            "space": {"key": self.space_key},
            "body": {"storage": {"value": self._markdown_to_confluence(content), "representation": "storage"}},
            "version": {"number": current_version + 1},
        }

        response = requests.put(url, auth=self.auth, headers=self.headers, json=data)

        if response.status_code == 200:
            print(f"✅ Updated page: {title}")
            return response.json()
        else:
            print(f"❌ Failed to update page: {response.status_code} - {response.text}")
            return {}

    def _markdown_to_confluence(self, markdown: str) -> str:
        """Basic markdown to Confluence storage format conversion"""
        # Simple conversion - for production use a proper converter library
        confluence = markdown

        # Headers
        confluence = confluence.replace("### ", "<h3>").replace("\n\n", "</h3>\n\n")
        confluence = confluence.replace("## ", "<h2>").replace("\n\n", "</h2>\n\n")
        confluence = confluence.replace("# ", "<h1>").replace("\n\n", "</h1>\n\n")

        # Code blocks
        import re

        confluence = re.sub(
            r"```(\w+)?\n(.*?)```",
            r'<ac:structured-macro ac:name="code"><ac:plain-text-body><![CDATA[\2]]></ac:plain-text-body></ac:structured-macro>',
            confluence,
            flags=re.DOTALL,
        )

        # Bold and italic
        confluence = re.sub(r"\*\*(.*?)\*\*", r"<strong>\1</strong>", confluence)
        confluence = re.sub(r"\*(.*?)\*", r"<em>\1</em>", confluence)

        # Line breaks
        confluence = confluence.replace("\n", "<br/>")

        return confluence
