import { systemMessage, makeAIRequest } from "./utils.js";
import marked from "marked";
import DOMPurify from "dompurify";

const userMessage = {
	role: "user",
	content:
		"What are a few gifting options for a hardcore Naruto fan ? Please include their overall price as well.",
};

const messages = [];

messages.push(systemMessage);
messages.push(userMessage);

const firstSuggestion = await makeAIRequest(messages);
let firstSuggestionHtml = marked.parse(firstSuggestion);
firstSuggestionHtml = DOMPurify.sanitize(firstSuggestionHtml);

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
let secondSuggestionHtml = marked.parse(secondSuggestion);
secondSuggestionHtml = DOMPurify.sanitize(secondSuggestionHtml);

console.log("\n\nSecond response from AI is: \n");
console.log(secondSuggestion);
