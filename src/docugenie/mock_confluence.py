class MockConfluenceTool:
    """A mock tool to simulate Confluence interactions."""

    def create_or_update_page(self, title: str, content: str, parent_id: str = None) -> dict:
        """
        Simulates creating or updating a Confluence page.

        Instead of making an API call, this method prints the provided
        title and content to the console.
        """
        print("\n" + "=" * 60)
        print("📝 Mock Confluence: Page Created/Updated")
        print(f"Title: {title}")
        # print(f"Content:\n{content}")
        print("=" * 60)
        return {"status": "success", "title": title}
