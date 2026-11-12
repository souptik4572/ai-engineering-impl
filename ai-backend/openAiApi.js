import OpenAI from "openai";
import { configDotenv } from "dotenv";

configDotenv()

const openAiClient = new OpenAI({
  baseURL: process.env.AI_URL,
  apiKey: process.env.AI_KEY,
  dangerouslyAllowBrowser: true
});

const userPrompt = "What is the best gift for a hardcore Naruto fan ? Make these suggestions thoughtful and practical. Your response must be under 100 words. Skip introductions and conclusions. Only output gift suggestions"

const userMessage = {
  role: "user",
  content: userPrompt
};

const aiResponse = await openAiClient.chat.completions.create({
  model: process.env.AI_MODEL,
  messages: [
    userMessage
  ],
  max_completion_tokens: 256
});

const responseContent = aiResponse.choices[0].message.content;

console.log("Response from AI is: \n\n");
console.log(responseContent);