import OpenAI from "openai";
import { configDotenv } from "dotenv";

configDotenv();

const openai = new OpenAI();

const prompt = "What is the current weather condition of Kolkata today ?";

console.log("The prompt is: " + prompt);

try {
    const response = await openai.chat.completions.create({
        model: process.env.OPENAI_AI_MODEL,
        messages: [
            {
                role: "user",
                content: prompt,
            },
        ],
    });

    console.log("AI Response: ");   
    console.log(response.choices[0].message.content);
} catch (error) {
    if (error.status === 401 || error.status === 403) {
        console.error(
            "Authentication error: Check your AI_KEY and make sure it’s valid.",
        );
    }
    else if (error.status >= 500) {
        console.error(
            "AI provider error: Something went wrong on the provider side. Try again shortly.",
        );
    }
    else {
        console.error("Unexpected error:", error.message || error);
    }
}