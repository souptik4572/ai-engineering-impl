import OpenAI from "openai";
import { configDotenv } from "dotenv";

configDotenv();

const openAi = new OpenAI({
	baseURL: process.env.AI_URL,
	apiKey: process.env.AI_KEY,
});

const systemMessage = {
	role: "system",
	content: `You are a helpful assistant that provides thoughtful 
    and practical suggestions on any topic that is asked upon. 
    Your responses must be strictly under 100 words. 
    Always skip introductions and conclusions. 
    Only output the suggestions directly.`,
};

const userMessage = {
	role: "user",
	content:
		"What are a few gifting options for a hardcore Naruto fan ? Please include their overall price as well.",
};

const makeAIRequest = async (messages) => {
    const response = await openAi.chat.completions.create({
        model: process.env.AI_MODEL,
        messages,
    });
    return response.choices[0].message.content;
}

const messages = [];

messages.push(systemMessage);
messages.push(userMessage);

const firstSuggestion = await makeAIRequest(messages);

console.log("First response from AI is: \n");
console.log(firstSuggestion);

const aiMessage = {
	role: "assistant",
	content: firstSuggestion,
};

messages.push(aiMessage);

messages.push({
	role: "user",
	content:
		"From the previous set of suggestions, mentioned by you, what would you choose ?",
});

const secondSuggestion = await makeAIRequest(messages);

console.log("\n\nSecond response from AI is: \n");
console.log(secondSuggestion);
