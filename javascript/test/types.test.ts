import { JobsClient } from "../src/index.js";

const client = new JobsClient({ apiKey: "test-key" });
void client.amazonJobsJob({"id": "sample"});
void client.request("amazon-jobs-job", {"id": "sample"});
const streamResponse: Promise<Response> = client.request("amazon-jobs-job", {"id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("amazon-jobs-job", {"id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.amazonJobsJob({"id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("amazon-jobs-job", {"id": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("amazon-jobs-job", {"id": "sample"}, { responseType: "text" });
void rawText;


void client.amazonJobsCategories();
void client.request("amazon-jobs-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.amazonJobsJob();
