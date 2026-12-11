import { createServer } from "node:http";
import { verifyWebhook, WebhookVerificationError } from "@reportei/connect";

createServer(async (req, res) => {
  const chunks: Buffer[] = [];
  for await (const chunk of req) chunks.push(chunk);

  try {
    const event = verifyWebhook(Buffer.concat(chunks), req.headers["connect-signature"] as string, process.env.CONNECT_WEBHOOK_SECRET!);
    if (event.type === "post.published") console.log("published", event.data.object);
    res.writeHead(204).end();
  } catch (error) {
    res.writeHead(error instanceof WebhookVerificationError ? 400 : 500).end();
  }
}).listen(3000);
