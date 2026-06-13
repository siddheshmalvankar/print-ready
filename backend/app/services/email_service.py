from app.core.config import Settings
from app.models.order import OrderPublic


class EmailService:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    async def send_order_confirmation(self, order: OrderPublic) -> None:
        await self._send(order.email, "Your PrintReady India order is confirmed", self._order_html(order))

    async def send_product_ready(self, order: OrderPublic) -> None:
        links = "".join(f'<li><a href="{file.url}">{file.format.upper()}</a></li>' for file in order.files)
        await self._send(order.email, "Your print-ready files are ready", f"<h1>Files ready</h1><ul>{links}</ul>")

    async def _send(self, to: str, subject: str, html: str) -> None:
        if self.settings.enable_fake_integrations:
            return
        import resend

        resend.api_key = self.settings.resend_api_key
        resend.Emails.send({"from": self.settings.email_from, "to": to, "subject": subject, "html": html})

    def _order_html(self, order: OrderPublic) -> str:
        return f"""
        <html><body>
          <h1>Thank you for your order</h1>
          <p>Order <strong>{order.id}</strong> is being prepared.</p>
          <p>We will email you again when the files are ready.</p>
        </body></html>
        """

