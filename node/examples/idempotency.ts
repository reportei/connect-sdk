import { Connect } from "@reportei/connect";

const client = new Connect().withCustomerToken(process.env.CUSTOMER_TOKEN!);

const { data, response } = await client.posts
  .createPost(
    {
      customer_integration: process.env.CONNECTION_UUID!,
      external_reference: "campaign-42",
      format: "feed",
      caption: "Novidades da semana",
      media: [{ type: "image", url: "https://file.connect.reportei.com/m/photo.jpg" }],
    },
    { idempotencyKey: "campaign-42-feed" },
  )
  .withResponse();

console.log(data.post.status, response.idempotentReplay);
