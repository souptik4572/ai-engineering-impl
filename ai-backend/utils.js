import OpenAI from "openai";
import { configDotenv } from "dotenv";

configDotenv();

export const openai = new OpenAI({
	baseURL: process.env.AI_URL,
	apiKey: process.env.AI_KEY,
});

export const systemMessage = {
	role: "system",
	content: `You are a helpful assistant that provides thoughtful 
    and practical suggestions on any topic that is asked upon. 
    Your responses must be strictly under 100 words. 
    Always skip introductions and conclusions. 
    Only output the suggestions directly.`,
};

export const makeAIRequest = async (messages) => {
	const response = await openai.chat.completions.create({
		model: process.env.AI_MODEL,
		messages,
	});
	return response.choices[0].message.content;
};
