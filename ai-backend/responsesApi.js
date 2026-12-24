import OpenAI from "openai";
import { configDotenv } from "dotenv";

configDotenv();

const openai = new OpenAI({
    baseURL: process.env.AI_URL,
    apiKey: process.env.AI_KEY,
});

let response = await openai.responses.create({
    model: process.env.AI_MODEL,
    input: "What are a few gifting options for a hardcore Naruto fan ? Please include their overall price as well."
});

let output = response.output_text;

console.log("Response from AI is: \n");
console.log(output);

response = await openai.responses.create({
    model: process.env.AI_MODEL,
    input: [
        {
            role: "system",
            content: `You are a helpful assistant that provides thoughtful 
            and practical suggestions on any topic that is asked upon. 
            Your responses must be strictly under 100 words. 
            Always skip introductions and conclusions.`
        },
        {
            role: "user",
            content: "What are a few gifting options for a hardcore Naruto fan ? Please include their overall price as well."
        }
    ],
    tools: [{type: "web-search", name: "search", description: "Useful for when you need to answer questions about current events or the current state of the world. You should ask targeted questions."}]
});

output = response.output_text;

console.log("\n\nAnother Response from AI is: \n");
console.log(output);