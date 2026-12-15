import { JobsClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new JobsClient({ apiKey });

  const companySearch = await client.companySearch({ slug: "openai" });
  console.log("companySearch", companySearch);
  const ashbyBoard = await client.ashbyBoard({ org: "openai", include_compensation: true });
  console.log("ashbyBoard", ashbyBoard);
