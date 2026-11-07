import OpenAI from "openai";
import { configDotenv } from "dotenv";

configDotenv()

/**
 * Challenge: Rebuild the AI request
 *
 * This interaction pattern shows up everywhere in AI apps.
 * Getting comfortable with it now will pay off later.
 *
 * Your task:
 * 1. Create an OpenAI client with your environment variables
 * 2. Create a prompt describing what you want the AI to do
 * 3. Wrap that prompt in a message object with the correct role
 * 4. Send a Chat Completions request using your client
 * 5. Extract and log only the AI generated text
 *
 * You can choose any prompt you like or stick to the
 * Gift Genie theme.
 *
 * 💡 Check the hints folder if you need help!
 */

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