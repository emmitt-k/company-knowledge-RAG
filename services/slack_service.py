import logging
from typing import Any, Dict, Optional
from slack_bolt import App
from slack_bolt.adapter.fastapi import SlackRequestHandler

logger = logging.getLogger(__name__)


class SlackService:
    def __init__(self, query_service, config):
        """Initialize Slack service with query handler and configuration."""
        self.query_service = query_service
        self.config = config
        self.app = App(
            token=self.config.SLACK_BOT_TOKEN,
            signing_secret=self.config.SLACK_SIGNING_SECRET
        )
        self.handler = SlackRequestHandler(self.app)
        
        # Register event handlers
        self._register_handlers()
    
    def _register_handlers(self):
        """Register Slack event handlers."""
        self.app.event("app_mention")(self.handle_mention)
        self.app.command("/ask")(self.handle_command)
    
    async def handle_mention(self, event: Dict[str, Any], say) -> None:
        """Handle direct mentions of the Slack bot."""
        try:
            query = event["text"].split(" ", 1)[1]  # Remove mention
            response = await self.query_service.process_query(query)
            await say(response)
        except Exception as e:
            logger.error(f"Error processing mention: {e}")
            await say("Sorry, I encountered an error processing your request.")
    
    async def handle_command(self, command: Dict[str, Any], ack, say) -> None:
        """Handle slash command queries."""
        try:
            query = command["text"]
            await ack()
            response = await self.query_service.process_query(query)
            await say(response)
        except Exception as e:
            logger.error(f"Error processing command: {e}")
            await say("Sorry, I encountered an error processing your request.")
    
    def get_handler(self):
        """Get the FastAPI request handler for Slack events."""
        return self.handler