import { openai } from "./utils.js";

const systemMessage = {
	role: "system",
	content: `You are the Gift Genie!
    Make your gift suggestions thoughtful and practical.
    The user will describe the gift's recipient. 
    Your response must be under 100 words. 
    Skip intros and conclusions. 
    Only output gift suggestions.`,
};

const userMessage = {
	role: "user",
	content:
		"What are a few gifting options for a hardcore Naruto fan ? Please include their overall price as well.",
};

const streams = await openai.chat.completions.create({
	model: process.env.AI_MODEL,
	messages: [systemMessage, userMessage],
	stream: true,
});

for await (const event of streams) {
	const content = event.choices[0].delta.content;
	if (content) {
		process.stdout.write(content);
	}
}
